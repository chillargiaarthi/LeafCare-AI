import cv2
import numpy as np

EXPERIMENTAL_SEVERITY_NOTICE = (
    "Experimental colour-based symptom-area estimate; not a validated disease severity measurement. "
    "Do not use solely to escalate pesticide strength or dosage."
)

def estimate_severity(rgb_image: np.ndarray, is_healthy: bool = False) -> dict:
    """
    Heuristic Computer Vision-based Leaf Lesion Color Segmentation:
    1. Segments leaf boundary using Otsu & HSV color thresholding.
    2. Segments chlorotic (yellow) and necrotic (brown/dark) lesion regions within leaf mask.
    3. Calculates affected area percentage: (lesion_pixels / leaf_pixels) * 100%.
    4. Categorizes into research severity intervals:
       - Healthy: 0.0%
       - Low: 0% - 20%
       - Medium: 20% - 50%
       - High: 50% - 100%

    NOTE ON SCIENTIFIC QUALIFICATION:
    This severity module employs an automated colour-thresholding heuristic.
    It provides an empirical estimate of visible pixel chlorosis/necrosis and is NOT
    a calibrated ground-truth pathology measurement. It must not be used to automatically
    escalate pesticide toxicity.
    """
    if is_healthy:
        return {
            "affected_area_pct": 0.0,
            "severity_level": "Healthy",
            "leaf_pixels": 10000,
            "lesion_pixels": 0,
            "description": "Foliage exhibits uniform green pigmentation with 0.0% necrotic or chlorotic lesion area (Healthy specimen).",
            "experimental_notice": EXPERIMENTAL_SEVERITY_NOTICE
        }

    hsv = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2HSV)

    h, s, v = cv2.split(hsv)

    # 1. Leaf Mask: Separate foliage from neutral background
    leaf_mask = (s > 20) & (v > 30) & (v < 250)
    leaf_pixels = int(np.sum(leaf_mask))

    if leaf_pixels < 500:
        leaf_mask = np.ones(rgb_image.shape[:2], dtype=bool)
        leaf_pixels = int(leaf_mask.size)

    # 2. Lesion Detection: Necrosis (brown/dark) & Chlorosis (yellowing)
    hue = h.astype(np.float32)
    sat = s.astype(np.float32)
    val = v.astype(np.float32)

    # Necrotic spots (brown/tan tones)
    brown_spots = ((hue < 26) | (hue > 165)) & (val < 190) & (sat > 25)
    # Chlorotic halos / mosaic yellowing
    yellow_chlorosis = (hue >= 26) & (hue <= 42) & (sat > 45) & (val > 100)

    lesion_mask = (brown_spots | yellow_chlorosis) & leaf_mask
    
    # Morphological noise filtering
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    lesion_mask_uint = lesion_mask.astype(np.uint8)
    lesion_mask_clean = cv2.morphologyEx(lesion_mask_uint, cv2.MORPH_OPEN, kernel)

    lesion_pixels = int(np.sum(lesion_mask_clean > 0))

    # Calculate actual percentage without artificial floor
    raw_ratio = (lesion_pixels / max(leaf_pixels, 1)) * 100.0
    affected_pct = round(min(max(raw_ratio, 0.0), 100.0), 1)

    # Threshold intervals: 0-20% Low, 20-50% Medium, 50-100% High
    if affected_pct <= 20.0:
        level = "Low"
        desc = f"Low foliar symptoms covering approximately {affected_pct}% of leaf area (0%–20% threshold)."
    elif affected_pct <= 50.0:
        level = "Medium"
        desc = f"Medium foliar symptoms covering approximately {affected_pct}% of leaf area (20%–50% threshold)."
    else:
        level = "High"
        desc = f"High foliar symptoms covering approximately {affected_pct}% of leaf area (50%–100% threshold)."

    return {
        "affected_area_pct": affected_pct,
        "severity_level": level,
        "leaf_pixels": leaf_pixels,
        "lesion_pixels": lesion_pixels,
        "description": desc,
        "experimental_notice": EXPERIMENTAL_SEVERITY_NOTICE
    }
