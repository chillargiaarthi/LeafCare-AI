import io
import os
import pytest
from PIL import Image
from starlette.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_root_serves_frontend():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert '<div id="root"></div>' in response.text

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["classes_count"] == 15
    assert data["weights_loaded"] is True
    assert data["weights_file"] == "efficientnet_b0_plantvillage15_full_best.pth"
    assert "decision-support" in data.get("positioning", "").lower()

def test_analyze_pipeline():
    sample_path = "frontend/public/sample_images/tomato_early_blight_leaf.jpg"
    assert os.path.exists(sample_path)
    with open(sample_path, "rb") as f:
        file_bytes = f.read()

    files = {"file": ("tomato_early_blight.jpg", file_bytes, "image/jpeg")}
    response = client.post("/analyze", files=files)
    
    assert response.status_code == 200
    data = response.json()
    assert data["crop"] == "Tomato"
    assert "early blight" in data["disease"].lower()
    assert "severity_level" in data
    assert "severity_pct" in data
    assert "experimental_severity_notice" in data
    assert len(data["gradcam_url"]) > 100
    assert "solution" in data
    assert "resistance_group" in data
    assert "registration_status" in data
    assert len(data["sources"]) <= 2
    assert "top_3_predictions" in data
    assert len(data["top_3_predictions"]) == 3
    assert "is_uncertain" in data
    assert data["is_uncertain"] is False

def test_analyze_uncertainty_handling():
    # Non-leaf / blank image should trigger uncertainty guard
    blank = Image.new("RGB", (224, 224), color=(128, 128, 128))
    buf = io.BytesIO()
    blank.save(buf, format="JPEG")

    files = {"file": ("blank.jpg", buf.getvalue(), "image/jpeg")}
    response = client.post("/analyze", files=files)

    assert response.status_code == 200
    data = response.json()
    assert data["is_uncertain"] is True
    assert data["uncertainty_message"] is not None
    assert len(data["solution"]) > 0
    assert len(data["dosage"]) > 0
    assert len(data["measures"]) > 0

def test_download_report_pdf():
    payload = {
        "crop": "Tomato",
        "disease": "Early Blight",
        "scientific_name": "Alternaria solani",
        "confidence": "99.3%",
        "severity_level": "Moderate",
        "severity_pct": 24.5,
        "severity_description": "Moderate foliar infection.",
        "solution": "Mancozeb 75% WP",
        "dosage": "2.5 g/L",
        "method": "Foliar spray",
        "frequency": "7 days",
        "measures": ["Prune lower leaves"],
        "sources": [{"name": "UC IPM", "url": "https://ipm.ucanr.edu/agriculture/tomato/early-blight/", "availability": "Checked"}],
        "disclaimer": "Statutory disclaimer.",
        "preview_base64": "data:image/jpeg;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==",
        "gradcam_base64": "data:image/jpeg;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=="
    }
    response = client.post("/download-report", json=payload)
    
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"
    assert len(response.content) > 1000
