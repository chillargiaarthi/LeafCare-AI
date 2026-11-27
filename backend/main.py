import os
import io
import time
import uuid
import base64
import asyncio
from typing import List, Dict, Any, Optional

import torch
import torch.nn.functional as F
from PIL import Image
import numpy as np
import cv2

from fastapi import FastAPI, File, UploadFile, Request, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from starlette.background import BackgroundTask

from backend.models.efficientnet import build_efficientnet_b0, CLASS_NAMES
from backend.services.gradcam import GradCAM
from backend.services.severity import estimate_severity, EXPERIMENTAL_SEVERITY_NOTICE
from backend.services.report_generator import generate_pdf_report
from backend.services.source_recommender import filter_reachable_sources
from backend.data.knowledge_base import (
    get_disease_identity,
    get_treatment_for,
    PESTICIDE_SAFETY_DISCLAIMER,
)
from backend.data.recommendations import enrich_sources, get_disease_identity_for_query

# Decompression bomb defense
Image.MAX_IMAGE_PIXELS = 10_000_000

app = FastAPI(
    title="LeafCare AI - Plant Pathology Decision-Support API",
    description="Explainable plant-disease screening and educational decision-support system for tomato, potato, and bell pepper — not a laboratory diagnosis or automatic pesticide prescription.",
    version="1.1.0"
)

# Clean up temporary PDF/image directory on startup
TMP_DIR = os.path.join(os.path.dirname(__file__), "tmp")
os.makedirs(TMP_DIR, exist_ok=True)
for item in os.listdir(TMP_DIR):
    item_path = os.path.join(TMP_DIR, item)
    if os.path.isfile(item_path):
        try:
            os.remove(item_path)
        except Exception:
            pass

# Restrict CORS to authorized origins
origins_env = os.getenv("CORS_ORIGINS", "")
if origins_env:
    allowed_origins = [o.strip() for o in origins_env.split(",") if o.strip()]
else:
    allowed_origins = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8000",
        "http://127.0.0.1:8000"
    ]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

WEIGHTS_PATH = os.path.join(
    os.path.dirname(__file__), "weights", "efficientnet_b0_plantvillage15_full_best.pth"
)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

if not os.path.exists(WEIGHTS_PATH):
    raise RuntimeError(
        f"[LeafCare AI Startup Error] Required trained model weights not found at: {WEIGHTS_PATH}."
    )

model = build_efficientnet_b0(num_classes=15, pretrained=False)
try:
    weights = torch.load(WEIGHTS_PATH, map_location=device, weights_only=True)
except TypeError:
    weights = torch.load(WEIGHTS_PATH, map_location=device)
model.load_state_dict(weights)
print(f"[LeafCare AI] Successfully loaded verified trained weights from {WEIGHTS_PATH}")
model.to(device)
model.eval()

# Grad-CAM target layer and thread-safe lock
target_layer = model.features[-1]
gradcam_service = GradCAM(model, target_layer)
_inference_lock = asyncio.Lock()


# Crop -> indices of its classes in CLASS_NAMES (used for hierarchical inference)
CROP_PREFIXES = {
    "Tomato": "Tomato___",
    "Potato": "Potato___",
    "Bell Pepper": "Pepper,_bell___",
}
CROP_CLASS_INDICES = {
    crop: np.array([i for i, name in enumerate(CLASS_NAMES) if name.startswith(prefix)])
    for crop, prefix in CROP_PREFIXES.items()
}
assert sum(len(v) for v in CROP_CLASS_INDICES.values()) == len(CLASS_NAMES)


def cleanup_temp_file(file_path: str):
    """Safely delete a file after response delivery."""
    try:
        if file_path and os.path.exists(file_path):
            os.remove(file_path)
    except Exception:
        pass


async def get_curated_treatment(class_name: str, severity_level: str) -> dict:
    """Return the local disease protocol with checked sources and status metadata."""
    stored = get_treatment_for(class_name, severity_level)
    curated_sources = enrich_sources(
        stored.get("sources", []), stored["crop"], stored["disease"]
    )
    checked_sources = await filter_reachable_sources(curated_sources)

    # Separate verified reachable from blocked or unavailable
    selected_sources = checked_sources[:2]
    return {
        **stored,
        "sources": selected_sources,
        "evidence": [],
        "treatment_origin": "",
    }


def _preprocess_and_infer_sync(pil_img: Image.Image):
    """Two-stage synchronous pipeline:
    STAGE 1: Leaf Detection & Input Quality Verification (executed FIRST)
    STAGE 2a: Plant identification (tomato / potato / bell pepper)
    STAGE 2b: Disease classification restricted to the identified plant's classes
    STAGE 3: Grad-CAM explainability & severity estimation
    """
    img_resized = pil_img.resize((224, 224), Image.BILINEAR)
    rgb_224 = np.array(img_resized)

    # ==============================================================
    # STAGE 1: LEAF DETECTION FIRST
    # ==============================================================
    std_dev = float(np.std(rgb_224))
    hsv_img = cv2.cvtColor(rgb_224, cv2.COLOR_RGB2HSV)
    mean_sat = float(np.mean(hsv_img[:, :, 1]))

    # Vegetative green and chlorotic/necrotic foliar pixel proportion
    h, s, v = cv2.split(hsv_img)
    green_foliage = (h >= 24) & (h <= 95) & (s >= 20) & (v >= 25)
    lesion_foliage = (((h < 24) | (h > 165)) & (v < 200) & (s > 25)) | ((h >= 24) & (h <= 45) & (s > 35) & (v > 80))
    foliage_mask = green_foliage | lesion_foliage
    foliage_ratio = float(np.sum(foliage_mask)) / float(foliage_mask.size)

    low_contrast = (std_dev < 15.0) or (mean_sat < 12.0)
    non_leaf = foliage_ratio < 0.08
    leaf_detected = bool(not (non_leaf or low_contrast))

    # ==============================================================
    # STAGE 2: DISEASE CLASSIFICATION (FOLLOWS LEAF DETECTION)
    # ==============================================================
    img_np = rgb_224.astype(np.float32) / 255.0
    mean = np.array([0.485, 0.456, 0.406], dtype=np.float32)
    std = np.array([0.229, 0.224, 0.225], dtype=np.float32)
    img_norm = (img_np - mean) / std

    tensor = torch.from_numpy(img_norm.transpose((2, 0, 1))).unsqueeze(0).to(device)

    # Forward pass with temperature calibration (T = 1.2)
    temperature = 1.2
    with torch.no_grad():
        logits = model(tensor)
        calibrated_probs = F.softmax(logits / temperature, dim=1).squeeze().cpu().numpy()

    # ----------------------------------------------------------
    # STAGE 2a: PLANT IDENTIFICATION
    # Sum the class probabilities belonging to each crop and pick
    # the crop with the highest total probability.
    # ----------------------------------------------------------
    plant_probabilities = {
        crop: float(np.sum(calibrated_probs[indices]))
        for crop, indices in CROP_CLASS_INDICES.items()
    }
    pred_plant = max(plant_probabilities, key=plant_probabilities.get)
    plant_confidence = plant_probabilities[pred_plant]

    # ----------------------------------------------------------
    # STAGE 2b: DISEASE CLASSIFICATION WITHIN THE IDENTIFIED PLANT
    # Only the identified crop's classes are compared; the other
    # crops' diseases are excluded. Probabilities are renormalised
    # within the crop (P(disease | plant)).
    # ----------------------------------------------------------
    crop_indices = CROP_CLASS_INDICES[pred_plant]
    crop_probs = calibrated_probs[crop_indices]
    conditional_probs = crop_probs / max(float(np.sum(crop_probs)), 1e-12)

    order = np.argsort(conditional_probs)[::-1]
    pred_idx = int(crop_indices[int(order[0])])
    pred_class = CLASS_NAMES[pred_idx]
    disease_confidence = float(conditional_probs[order[0]])

    # Overall confidence = P(plant) x P(disease | plant)
    confidence_val = float(plant_confidence * disease_confidence)

    second_disease_confidence = float(conditional_probs[order[1]]) if len(order) > 1 else 0.0
    confidence_margin = float(disease_confidence - second_disease_confidence)

    top_3_predictions = [
        {
            "class_name": CLASS_NAMES[int(crop_indices[int(k)])],
            "confidence": round(float(conditional_probs[k]), 4),
            "percentage": f"{round(float(conditional_probs[k]) * 100.0, 1)}%",
        }
        for k in order[:3]
    ]

    low_confidence = (
        (plant_confidence < 0.50)
        or (confidence_val < 0.35)
        or (confidence_margin < 0.06)
    )
    is_uncertain = bool(not leaf_detected or low_confidence)

    if non_leaf:
        uncertainty_message = "Stage 1 check: Non-leaf or uninformative subject detected. Displaying reference guidance for closest match; please re-capture a clear photo focusing on a single leaf."
    elif low_contrast:
        uncertainty_message = "Stage 1 check: Low-contrast or poorly illuminated image detected. Displaying reference guidance for closest match; please re-capture in good lighting on a neutral background."
    elif low_confidence:
        uncertainty_message = "Preliminary screening advisory: Diagnostic confidence is moderate. Stored reference IPM guidance is shown below; confirm symptoms with local extension before chemical intervention."
    else:
        uncertainty_message = None

    # STAGE 3: Grad-CAM Explainability & Severity Analysis
    cam_heatmap, _ = gradcam_service.generate(tensor, target_class=pred_idx)
    overlay_img = GradCAM.overlay_heatmap(rgb_224, cam_heatmap, alpha=0.55)

    buffer = io.BytesIO()
    Image.fromarray(overlay_img).save(buffer, format="JPEG", quality=88)
    gradcam_b64 = f"data:image/jpeg;base64,{base64.b64encode(buffer.getvalue()).decode('utf-8')}"

    orig_buffer = io.BytesIO()
    pil_img.resize((300, 300)).save(orig_buffer, format="JPEG", quality=88)
    original_b64 = f"data:image/jpeg;base64,{base64.b64encode(orig_buffer.getvalue()).decode('utf-8')}"

    is_healthy = "healthy" in pred_class.lower()
    severity_info = estimate_severity(rgb_224, is_healthy=is_healthy)

    return {
        "leaf_detected": leaf_detected,
        "pred_plant": pred_plant,
        "plant_confidence": plant_confidence,
        "plant_probabilities": plant_probabilities,
        "disease_confidence": disease_confidence,
        "pred_class": pred_class,
        "confidence_val": confidence_val,
        "confidence_margin": confidence_margin,
        "top_3_predictions": top_3_predictions,
        "is_uncertain": is_uncertain,
        "uncertainty_message": uncertainty_message,
        "gradcam_b64": gradcam_b64,
        "original_b64": original_b64,
        "severity_info": severity_info,
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model": "EfficientNet-B0",
        "positioning": "Screening and decision-support prototype (not autonomous prescription)",
        "weights_file": os.path.basename(WEIGHTS_PATH),
        "classes_count": len(CLASS_NAMES),
        "weights_loaded": os.path.exists(WEIGHTS_PATH),
        "device": str(device)
    }


@app.post("/analyze")
async def analyze_full_pipeline(request: Request, file: UploadFile = File(...)):
    # Stream-read and enforce 10MB limit upfront
    content_length = request.headers.get("content-length")
    if content_length and int(content_length) > 10 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="Uploaded file exceeds 10MB limit.")

    MAX_BYTES = 10 * 1024 * 1024
    chunks = []
    total_bytes = 0
    while True:
        chunk = await file.read(65536)
        if not chunk:
            break
        total_bytes += len(chunk)
        if total_bytes > MAX_BYTES:
            raise HTTPException(status_code=413, detail="Uploaded file exceeds 10MB limit.")
        chunks.append(chunk)

    contents = b"".join(chunks)

    try:
        pil_img = Image.open(io.BytesIO(contents))
        # Validate dimensions
        w, h = pil_img.size
        if w < 20 or h < 20:
            raise HTTPException(status_code=400, detail="Image dimensions are too small (< 20px).")
        if w > 6000 or h > 6000:
            raise HTTPException(status_code=400, detail="Image dimensions exceed 6000x6000 limit.")
        pil_img = pil_img.convert("RGB")
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=400, detail="Corrupted or invalid image format.")

    # Execute CPU inference and Grad-CAM in thread pool with lock
    async with _inference_lock:
        infer_result = await asyncio.to_thread(_preprocess_and_infer_sync, pil_img)

    pred_class = infer_result["pred_class"]
    confidence_val = infer_result["confidence_val"]
    confidence_margin = infer_result["confidence_margin"]
    top_3_predictions = infer_result["top_3_predictions"]
    is_uncertain = infer_result["is_uncertain"]
    uncertainty_message = infer_result["uncertainty_message"]
    gradcam_b64 = infer_result["gradcam_b64"]
    original_b64 = infer_result["original_b64"]
    severity_info = infer_result["severity_info"]

    identity = get_disease_identity(pred_class)
    if not identity:
        raise HTTPException(status_code=500, detail=f"Predicted class '{pred_class}' has no metadata.")

    # Always populate treatment guidance with stored knowledge base protocol
    treatment_info = await get_curated_treatment(
        pred_class, severity_info["severity_level"]
    )

    if is_uncertain:
        treatment_info["treatment_origin"] = ""

    return {
        "crop": treatment_info["crop"],
        "disease": treatment_info["disease"],
        "scientific_name": treatment_info["scientific_name"],
        "is_healthy": treatment_info["is_healthy"],
        "class_name": pred_class,
        "identified_plant": infer_result["pred_plant"],
        "plant_confidence": f"{round(infer_result['plant_confidence'] * 100.0, 1)}%",
        "plant_probabilities": {
            crop: round(prob, 4) for crop, prob in infer_result["plant_probabilities"].items()
        },
        "disease_confidence": f"{round(infer_result['disease_confidence'] * 100.0, 1)}%",
        "confidence": f"{round(confidence_val * 100.0, 1)}%",
        "confidence_float": round(confidence_val, 4),
        "confidence_margin": round(confidence_margin, 4),
        "leaf_detected": infer_result.get("leaf_detected", True),
        "is_uncertain": is_uncertain,
        "uncertainty_message": uncertainty_message,
        "top_3_predictions": top_3_predictions,
        "severity_level": severity_info["severity_level"],
        "severity_pct": severity_info["affected_area_pct"],
        "severity_description": severity_info["description"],
        "experimental_severity_notice": EXPERIMENTAL_SEVERITY_NOTICE,
        "preview_url": original_b64,
        "gradcam_url": gradcam_b64,
        "solution": treatment_info["solution"],
        "dosage": treatment_info["dosage"],
        "method": treatment_info["method"],
        "frequency": treatment_info["frequency"],
        "measures": treatment_info["measures"],
        "supporting_source": treatment_info.get("supporting_source", ""),
        "evidence_quote": treatment_info.get("evidence_quote", ""),
        "applicable_country": treatment_info.get("applicable_country", "Global"),
        "applicable_crop": treatment_info.get("applicable_crop", treatment_info["crop"]),
        "registration_status": treatment_info.get("registration_status", "Requires verification"),
        "last_reviewed": treatment_info.get("last_reviewed", "2024-11"),
        "pre_harvest_interval_days": treatment_info.get("pre_harvest_interval_days", 0),
        "re_entry_interval_hours": treatment_info.get("re_entry_interval_hours", 0),
        "resistance_group": treatment_info.get("resistance_group", "None"),
        "professional_confirmation_required": treatment_info.get("professional_confirmation_required", True),
        "sources": treatment_info["sources"],
        "evidence": treatment_info.get("evidence", []),
        "treatment_origin": treatment_info.get("treatment_origin"),
        "disclaimer": treatment_info["disclaimer"]
    }


@app.get("/api/recommendations")
async def get_recommendations(
    crop: str,
    disease: str,
    severity_level: str = "Moderate",
    severity_pct: float = 0.0,
):
    identity = get_disease_identity_for_query(crop, disease)
    if not identity:
        raise HTTPException(
            status_code=404,
            detail={"message": "Unsupported crop or disease", "sources": []},
        )
    return await get_curated_treatment(identity["class_name"], severity_level)


class PDFReportRequest(BaseModel):
    crop: str
    disease: str
    scientific_name: str = "N/A"
    confidence: str
    severity_level: str
    severity_pct: float
    severity_description: str = ""
    solution: str
    dosage: str
    method: str
    frequency: str
    measures: List[str] = Field(default_factory=list)
    supporting_source: str = ""
    evidence_quote: str = ""
    applicable_country: str = "Global"
    registration_status: str = ""
    pre_harvest_interval_days: Optional[int] = None
    re_entry_interval_hours: Optional[int] = None
    resistance_group: str = ""
    sources: List[Dict[str, str]] = Field(default_factory=list)
    evidence: List[Dict[str, Any]] = Field(default_factory=list)
    treatment_origin: str = ""
    disclaimer: str = PESTICIDE_SAFETY_DISCLAIMER
    preview_base64: str
    gradcam_base64: str


@app.post("/download-report")
async def download_report_pdf(req: PDFReportRequest):
    # Enforce base64 payload size boundaries
    if len(req.preview_base64) > 8 * 1024 * 1024 or len(req.gradcam_base64) > 8 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="Image payload too large for PDF rendering.")

    unique_id = uuid.uuid4().hex
    orig_path = os.path.join(TMP_DIR, f"leaf_{unique_id}.jpg")
    grad_path = os.path.join(TMP_DIR, f"grad_{unique_id}.jpg")
    pdf_path = os.path.join(TMP_DIR, f"LeafCare_Report_{unique_id}.pdf")

    try:
        orig_data = req.preview_base64.split(",")[-1]
        with open(orig_path, "wb") as f:
            f.write(base64.b64decode(orig_data))
    except Exception:
        orig_path = ""

    try:
        grad_data = req.gradcam_base64.split(",")[-1]
        with open(grad_path, "wb") as f:
            f.write(base64.b64decode(grad_data))
    except Exception:
        grad_path = ""

    try:
        report_data = req.model_dump() if hasattr(req, "model_dump") else req.dict()
        generate_pdf_report(report_data, orig_path, grad_path, pdf_path)
    finally:
        # Clean up temporary images immediately
        cleanup_temp_file(orig_path)
        cleanup_temp_file(grad_path)

    # Deliver PDF and automatically delete it once response is completed
    return FileResponse(
        pdf_path,
        media_type="application/pdf",
        filename=f"LeafCare_Report_{req.crop}_{req.disease.replace(' ', '_')}.pdf",
        background=BackgroundTask(cleanup_temp_file, pdf_path)
    )


# Serve built React frontend if present
FRONTEND_DIST_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")
)
if os.path.isdir(FRONTEND_DIST_DIR):
    app.mount("/", StaticFiles(directory=FRONTEND_DIST_DIR, html=True), name="frontend")
