import io
import os
import time
import pytest
from PIL import Image
import numpy as np
import torch
from concurrent.futures import ThreadPoolExecutor
from starlette.testclient import TestClient

from backend.main import app, TMP_DIR
from backend.models.efficientnet import CLASS_NAMES
from backend.data.knowledge_base import (
    AGRONOMIC_KNOWLEDGE_BASE,
    get_disease_identity,
    get_treatment_for,
)
from backend.services.severity import estimate_severity, EXPERIMENTAL_SEVERITY_NOTICE
from backend.services.gradcam import GradCAM
from backend.services.source_recommender import check_source_link, _SOURCE_CHECK_CACHE

client = TestClient(app)


def test_all_15_classes_in_knowledge_base():
    """Verify that all 15 classes exist and have rigorous safety metadata."""
    assert len(CLASS_NAMES) == 15
    for class_name in CLASS_NAMES:
        assert class_name in AGRONOMIC_KNOWLEDGE_BASE, f"Missing class in knowledge base: {class_name}"
        record = AGRONOMIC_KNOWLEDGE_BASE[class_name]
        
        # Verify identity fields
        assert "crop" in record and record["crop"]
        assert "disease" in record and record["disease"]
        assert "scientific_name" in record and record["scientific_name"]
        assert "is_healthy" in record

        # Verify sources: no UTM tracking tags and valid domains
        assert "sources" in record and len(record["sources"]) >= 1
        for s in record["sources"]:
            assert "url" in s and s["url"].startswith("https://")
            assert "utm_source" not in s["url"], f"UTM parameter found in source URL: {s['url']}"

        # Verify treatments for each severity level
        treatments = record["treatments"]
        if record["is_healthy"]:
            assert "Healthy" in treatments
            levels_to_check = ["Healthy"]
        else:
            assert "Mild" in treatments
            assert "Moderate" in treatments
            assert "Severe" in treatments
            levels_to_check = ["Mild", "Moderate", "Severe"]

        for lvl in levels_to_check:
            t = treatments[lvl]
            assert "solution" in t and len(t["solution"]) > 10
            assert "method" in t
            assert "dosage" in t
            assert "frequency" in t
            assert "measures" in t and len(t["measures"]) >= 1
            assert "supporting_source" in t and len(t["supporting_source"]) > 5
            assert "registration_status" in t
            assert "resistance_group" in t
            assert "pre_harvest_interval_days" in t
            assert "re_entry_interval_hours" in t
            assert "professional_confirmation_required" in t


def test_unknown_class_raises_error():
    """Verify that unknown classes raise KeyError instead of silently falling back to Early Blight."""
    with pytest.raises(KeyError) as exc_info:
        get_treatment_for("Unsupported_Crop___Unknown_Fungus")
    assert "Unknown class" in str(exc_info.value)

    assert get_disease_identity("Unsupported_Crop___Unknown_Fungus") is None


def test_api_recommendations_404_for_unknown_crop():
    """Verify that unsupported crop/disease query returns 404."""
    response = client.get("/api/recommendations?crop=Mango&disease=Anthracnose")
    assert response.status_code == 404
    assert "Unsupported crop" in response.text


def test_severity_all_levels_and_disclaimer():
    """Verify all severity levels and that experimental notice is returned."""
    # 1. Healthy test
    healthy_img = np.zeros((224, 224, 3), dtype=np.uint8)
    healthy_img[:, :] = [34, 139, 34]  # Forest green
    res_healthy = estimate_severity(healthy_img, is_healthy=True)
    assert res_healthy["severity_level"] == "Healthy"
    assert res_healthy["affected_area_pct"] == 0.0
    assert "experimental_notice" in res_healthy
    assert "Experimental" in res_healthy["experimental_notice"]

    # 2. Low test (<= 20%)
    low_img = np.zeros((224, 224, 3), dtype=np.uint8)
    low_img[:, :] = [34, 139, 34]  # Green
    low_img[10:30, 10:30] = [139, 69, 19]  # Small brown necrotic patch (<20%)
    res_low = estimate_severity(low_img, is_healthy=False)
    assert res_low["severity_level"] in ["Low", "Medium"]
    assert "experimental_notice" in res_low

    # 3. High test (> 50%)
    high_img = np.zeros((224, 224, 3), dtype=np.uint8)
    high_img[:, :] = [100, 60, 20]  # Brown necrosis
    res_high = estimate_severity(high_img, is_healthy=False)
    assert res_high["severity_level"] == "High"
    assert res_high["affected_area_pct"] > 50.0


def test_corrupted_image_upload_rejected():
    """Verify that non-image or corrupted uploads return HTTP 400."""
    files = {"file": ("corrupt.jpg", b"NOT_A_VALID_JPEG_IMAGE_DATA_12345", "image/jpeg")}
    response = client.post("/analyze", files=files)
    assert response.status_code == 400
    assert "corrupted" in response.json()["detail"].lower()


def test_image_dimension_bounds():
    """Verify that tiny images (<20px) are rejected."""
    tiny = Image.new("RGB", (10, 10), color=(0, 200, 0))
    buf = io.BytesIO()
    tiny.save(buf, format="JPEG")

    files = {"file": ("tiny.jpg", buf.getvalue(), "image/jpeg")}
    response = client.post("/analyze", files=files)
    assert response.status_code == 400
    assert "too small" in response.json()["detail"].lower()


def test_concurrency_thread_safety_gradcam():
    """Verify that multiple concurrent threads calling GradCAM do not race or fail."""
    from backend.main import model, target_layer
    cam = GradCAM(model, target_layer)

    dummy_tensor = torch.zeros((1, 3, 224, 224), dtype=torch.float32)

    def run_worker(thread_id):
        heatmap, target = cam.generate(dummy_tensor, target_class=0)
        assert heatmap.shape == (7, 7)
        assert target == 0
        overlay = GradCAM.overlay_heatmap(np.zeros((224, 224, 3), dtype=np.uint8), heatmap)
        assert overlay.shape == (224, 224, 3)
        return True

    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(run_worker, i) for i in range(8)]
        results = [f.result() for f in futures]
    assert all(results)


def test_source_recommender_cache():
    """Verify that source link checks are cached in memory for 24h."""
    test_src = {"name": "UC IPM", "url": "https://ipm.ucanr.edu/agriculture/tomato/early-blight/"}
    now = time.time()
    _SOURCE_CHECK_CACHE[test_src["url"]] = {
        "availability": "Checked",
        "final_url": test_src["url"],
        "timestamp": now,
        "last_checked_at": "2026-10-17 12:00:00 UTC",
    }

    import asyncio
    res = asyncio.run(check_source_link(test_src))
    assert res["availability"] == "Checked"
    assert res["last_checked_at"] == "2026-10-17 12:00:00 UTC"


def test_pdf_temporary_file_cleanup():
    """Verify that generated PDF and intermediate images are deleted from disk."""
    initial_files = os.listdir(TMP_DIR)

    payload = {
        "crop": "Bell Pepper",
        "disease": "Bacterial Spot",
        "scientific_name": "Xanthomonas euvesicatoria",
        "confidence": "96.4%",
        "severity_level": "Mild",
        "severity_pct": 8.2,
        "severity_description": "Mild foliar lesions.",
        "solution": "Copper Hydroxide 77% WP",
        "dosage": "2.0 g/L",
        "method": "Foliar mist",
        "frequency": "Every 10 days",
        "measures": ["Drip irrigation exclusively"],
        "supporting_source": "UC IPM Peppers",
        "registration_status": "Requires verification",
        "resistance_group": "FRAC M01",
        "pre_harvest_interval_days": 1,
        "re_entry_interval_hours": 24,
        "sources": [{"name": "UC IPM", "url": "https://ipm.ucanr.edu/agriculture/peppers/bacterial-spot/", "availability": "Checked"}],
        "disclaimer": "Statutory disclaimer.",
        "preview_base64": "data:image/jpeg;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
        "gradcam_base64": "data:image/jpeg;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
    }

    response = client.post("/download-report", json=payload)
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"

    # Verify intermediate image files were immediately deleted
    current_files = os.listdir(TMP_DIR)
    jpg_files = [f for f in current_files if f.endswith(".jpg")]
    assert len(jpg_files) == 0, f"Found orphaned temp images in {TMP_DIR}: {jpg_files}"
