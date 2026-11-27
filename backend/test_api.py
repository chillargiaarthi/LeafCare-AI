import requests

def test_pipeline():
    url = "http://127.0.0.1:8000/analyze"
    img_path = "frontend/public/sample_images/tomato_early_blight_leaf.jpg"
    with open(img_path, "rb") as f:
        resp = requests.post(url, files={"file": f})
    
    print("Status Code:", resp.status_code)
    assert resp.status_code == 200, "Inference failed"
    data = resp.json()
    print("Crop:", data["crop"])
    print("Disease:", data["disease"])
    print("Confidence:", data["confidence"])
    print("Severity:", data["severity_level"], f"({data['severity_pct']}%)")
    print("GradCAM returned length:", len(data["gradcam_url"]))
    print("Solution:", data["solution"])
    print("Disclaimer:", data["disclaimer"][:60], "...")

if __name__ == "__main__":
    test_pipeline()
