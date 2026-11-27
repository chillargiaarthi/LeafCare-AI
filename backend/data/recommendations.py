"""Verified crop/disease recommendations exposed by the FastAPI service."""

from __future__ import annotations

import re
from typing import Dict, Iterable, List, Optional
from urllib.parse import urlparse

from backend.data.knowledge_base import AGRONOMIC_KNOWLEDGE_BASE, get_treatment_for


SOURCE_TYPES = {
    "agritech.tnau.ac.in": "University extension",
    "icar.org.in": "Government agricultural guidance",
    "kvkicar.in": "Agricultural extension",
    "cabidigitallibrary.org": "Crop-protection reference",
    "plantwiseplusknowledgebank.org": "Crop-protection reference",
    "fao.org": "International agricultural guidance",
    "ipm.ucanr.edu": "University IPM guidance",
    "cpri.icar.gov.in": "Government crop research",
    "iihr.res.in": "Government horticultural research",
    "nbair.res.in": "Government biological-control research",
}

SOURCE_PUBLISHERS = {
    "agritech.tnau.ac.in": "Tamil Nadu Agricultural University",
    "icar.org.in": "Indian Council of Agricultural Research",
    "cpri.icar.gov.in": "ICAR — Central Potato Research Institute",
    "iihr.res.in": "ICAR — Indian Institute of Horticultural Research",
    "ipm.ucanr.edu": "University of California Statewide IPM Program",
    "cabidigitallibrary.org": "CABI Digital Library",
    "plantwiseplusknowledgebank.org": "CABI PlantwisePlus Knowledge Bank",
    "fao.org": "Food and Agriculture Organization of the United Nations",
}

SYMPTOMS_BY_CLASS = {
    "Tomato___healthy": ["Uniform green foliage", "No characteristic disease lesions", "Normal leaf shape and vigour"],
    "Tomato___Early_blight": ["Brown lesions with concentric target-like rings", "Yellow tissue around older spots", "Damage commonly begins on older lower leaves"],
    "Tomato___Late_blight": ["Water-soaked irregular dark lesions", "Rapid browning in cool wet weather", "White growth may appear on leaf undersides"],
    "Tomato___Bacterial_spot": ["Small dark water-soaked spots", "Yellow halos around some lesions", "Raised or scabby spots may occur on fruit"],
    "Tomato___Leaf_Mold": ["Pale yellow patches on upper leaf surfaces", "Olive-green to brown growth beneath leaves", "Lower leaves curl and dry as infection advances"],
    "Tomato___Septoria_leaf_spot": ["Numerous small circular spots with pale centres", "Dark lesion margins", "Symptoms commonly begin on lower leaves"],
    "Tomato___Spider_mites Two-spotted_spider_mite": ["Fine yellow or white stippling", "Bronzing and drying leaves", "Fine webbing beneath leaves in heavier infestations"],
    "Tomato___Target_Spot": ["Circular brown lesions with concentric rings", "Yellow halos around expanding lesions", "Premature leaf drop in severe infection"],
    "Tomato___Tomato_mosaic_virus": ["Mottled light and dark green tissue", "Leaf distortion or narrowing", "Reduced uneven plant growth"],
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": ["Upward curling leaf margins", "Yellowing between veins", "Stunting and reduced fruit set"],
    "Potato___healthy": ["Uniform green foliage", "No characteristic disease lesions", "Normal leaf shape and vigour"],
    "Potato___Early_blight": ["Dark target-like spots on older leaves", "Yellowing around expanding lesions", "Lower foliage dries first"],
    "Potato___Late_blight": ["Irregular water-soaked lesions", "Rapid darkening and foliage collapse", "White growth may appear beneath lesions"],
    "Pepper,_bell___healthy": ["Uniform green foliage", "No characteristic disease lesions", "Normal leaf shape and vigour"],
    "Pepper,_bell___Bacterial_spot": ["Brown or black leaf spots", "Yellowing around affected tissue", "Severely affected leaves may fall"],
}


def normalize(value: str) -> str:
    value = re.sub(r"\([^)]*\)", " ", value or "")
    return re.sub(r"[^a-z0-9]+", " ", value.casefold()).strip()


def _source_type(url: str) -> str:
    hostname = (urlparse(url).hostname or "").casefold()
    for domain, source_type in SOURCE_TYPES.items():
        if hostname == domain or hostname.endswith(f".{domain}"):
            return source_type
    return "Verified agricultural reference"


def _source_publisher(url: str) -> str:
    hostname = (urlparse(url).hostname or "").casefold()
    for domain, publisher in SOURCE_PUBLISHERS.items():
        if hostname == domain or hostname.endswith(f".{domain}"):
            return publisher
    return hostname or "Agricultural publisher"


def enrich_sources(
    sources: Iterable[Dict[str, str]], crop: str, disease: str, origin: str = "Curated knowledge base"
) -> List[Dict[str, str]]:
    enriched = []
    seen = set()
    for source in sources:
        url = source.get("url", "").strip()
        if not url or url in seen:
            continue
        title = (source.get("title") or source.get("name") or "Agricultural reference").strip()
        enriched.append(
            {
                "name": title,
                "title": title,
                "description": source.get("description")
                or f"Guidance supporting identification and management of {disease} in {crop}.",
                "type": source.get("type") or source.get("sourceType") or _source_type(url),
                "publisher": source.get("publisher") or _source_publisher(url),
                "origin": source.get("origin") or origin,
                "url": url,
            }
        )
        seen.add(url)
    return enriched


def merge_sources(
    curated: Iterable[Dict[str, str]], discovered: Iterable[Dict[str, str]], limit: int = 6
) -> List[Dict[str, str]]:
    curated_sources = list(curated)
    discovered_sources = list(discovered)

    # Live grounded discoveries are shown first. Curated disease-specific pages
    # provide the stable fallback; generic homepages are last-resort links.
    curated_deep = [
        source for source in curated_sources
        if urlparse(source.get("url", "")).path.rstrip("/")
    ]
    curated_generic = [source for source in curated_sources if source not in curated_deep]

    merged = []
    seen = set()
    for source in [*discovered_sources, *curated_deep, *curated_generic]:
        url = source.get("url", "")
        if not url or url in seen:
            continue
        merged.append(source)
        seen.add(url)
        if len(merged) >= limit:
            break
    return merged


def _find_class_key(crop: str, disease: str) -> Optional[str]:
    wanted_crop = normalize(crop)
    wanted_disease = normalize(disease)
    disease_aliases = {wanted_disease}
    if wanted_disease == "bacterial leaf spot":
        disease_aliases.add("bacterial spot")
    crop_aliases = {wanted_crop}
    if wanted_crop in {"pepper", "chilli", "chilli pepper", "chilli bell pepper"}:
        crop_aliases.add("bell pepper")

    candidates = []
    for class_key, record in AGRONOMIC_KNOWLEDGE_BASE.items():
        if normalize(record["crop"]) not in crop_aliases:
            continue
        record_disease = normalize(record["disease"])
        if record_disease in disease_aliases:
            return class_key
        if any(record_disease in alias or alias in record_disease for alias in disease_aliases):
            candidates.append(class_key)
    return candidates[0] if len(candidates) == 1 else None


def get_verified_recommendation(
    crop: str, disease: str, severity_level: str = "Moderate"
) -> Optional[dict]:
    class_key = _find_class_key(crop, disease)
    if not class_key:
        return None

    result = get_treatment_for(class_key, severity_level)
    result["diagnosis_status"] = "Possible disease — image-based prediction"
    result["symptoms"] = SYMPTOMS_BY_CLASS.get(
        class_key,
        ["Localized discoloration or tissue damage", "Lesion pattern consistent with the predicted class"],
    )
    result["treatment"] = [
        result["solution"],
        result["method"],
        *result.get("measures", []),
    ]
    result["sources"] = enrich_sources(result.get("sources", []), result["crop"], result["disease"])
    return result


def get_disease_identity_for_query(crop: str, disease: str) -> Optional[dict]:
    """Resolve a supported crop/disease without reading its stored treatment."""
    class_key = _find_class_key(crop, disease)
    if not class_key:
        return None
    record = AGRONOMIC_KNOWLEDGE_BASE[class_key]
    return {
        "class_name": class_key,
        "crop": record["crop"],
        "disease": record["disease"],
        "scientific_name": record["scientific_name"],
        "is_healthy": record["is_healthy"],
    }

