import requests

def test_pdf():
    analyze_url = "http://127.0.0.1:8000/analyze"
    img_path = "frontend/public/sample_images/tomato_early_blight_leaf.jpg"
    with open(img_path, "rb") as f:
        resp = requests.post(analyze_url, files={"file": f})
    data = resp.json()

    pdf_url = "http://127.0.0.1:8000/download-report"
    payload = {
        "crop": data["crop"],
        "disease": data["disease"],
        "scientific_name": data["scientific_name"],
        "confidence": data["confidence"],
        "severity_level": data["severity_level"],
        "severity_pct": data["severity_pct"],
        "severity_description": data["severity_description"],
        "solution": data["solution"],
        "dosage": data["dosage"],
        "method": data["method"],
        "frequency": data["frequency"],
        "measures": data["measures"],
        "disclaimer": data["disclaimer"],
        "preview_base64": data["preview_url"],
        "gradcam_base64": data["gradcam_url"]
    }

    pdf_resp = requests.post(pdf_url, json=payload)
    print("PDF Download Status Code:", pdf_resp.status_code)
    assert pdf_resp.status_code == 200
    with open("backend/test_output.pdf", "wb") as f:
        f.write(pdf_resp.content)
    print("Successfully generated and saved real PDF (bytes):", len(pdf_resp.content))

if __name__ == "__main__":
    test_pdf()
