"""
Agronomic Knowledge Base for LeafCare AI
Comprehensive Integrated Pest Management (IPM), cultural controls, chemical guidance,
and statutory safety metadata for 15 crop-disease classes.

SAFETY PRINCIPLES:
- Cultural, sanitation, and biological controls are presented first.
- Chemical recommendations are labeled as options requiring local label and regulatory verification.
- Antibiotic use is restricted and clearly flagged.
- Severe ratings do NOT automatically trigger uncontrolled chemical escalation.
- Full regulatory metadata: FRAC/IRAC codes, PHI, REI, registration status, and supporting sources.
"""

from typing import Dict, Any, Optional

PESTICIDE_SAFETY_DISCLAIMER = (
    "STATUTORY PESTICIDE SAFETY & REGULATORY DISCLAIMER: "
    "Fungicides, bactericides, and acaricides must be applied in strict adherence to local agricultural regulations, "
    "approved label instructions, Central Insecticides Board (CIB/RC) guidelines, and standard pre-harvest intervals (PHI). "
    "Always wear certified Personal Protective Equipment (PPE) including chemical-resistant gloves, respirators, and eye protection. "
    "Calibrate spray equipment prior to chemical dispensing and never dispose of rinse solutions into natural water bodies. "
    "This AI system is a decision-support prototype—consult a local agricultural extension officer or certified agronomist for prescription."
)

AGRONOMIC_KNOWLEDGE_BASE: Dict[str, Dict[str, Any]] = {
    # ------------------ TOMATO (10 CLASSES) ------------------
    "Tomato___healthy": {
        "crop": "Tomato",
        "disease": "Healthy",
        "scientific_name": "Solanum lycopersicum",
        "is_healthy": True,
        "treatments": {
            "Healthy": {
                "solution": "No fungicide or bactericide required. Maintain optimal cultural sanitation and preventive nutrition.",
                "dosage": "Balanced NPK (10:10:10) fertigation based on regular soil testing.",
                "method": "Sub-canopy drip irrigation; keep leaf foliage dry to prevent fungal germination.",
                "frequency": "Scout bi-weekly for early pest/pathogen symptoms.",
                "measures": [
                    "Maintain sub-canopy drip irrigation without wetting foliage.",
                    "Prune lower suckers to maintain open airflow and light penetration.",
                    "Scout twice weekly for early whitefly, aphid, or fungal lesion signs."
                ],
                "supporting_source": "FAO Plant Production and Protection Series No. 44 (Good Agricultural Practices for Greenhouse Vegetable Crops)",
                "evidence_quote": "Optimal plant nutrition and drip irrigation without foliage wetting maintain leaf barrier resistance.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Non-chemical cultural management",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 0,
                "re_entry_interval_hours": 0,
                "resistance_group": "None / Cultural",
                "professional_confirmation_required": False
            }
        },
        "sources": [
            {"name": "UC IPM — Tomato Pest Management Guidelines", "url": "https://ipm.ucanr.edu/agriculture/tomato/", "type": "University IPM guidance"},
            {"name": "TNAU — Tomato Crop Management", "url": "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", "type": "Agricultural extension"}
        ]
    },
    "Tomato___Early_blight": {
        "crop": "Tomato",
        "disease": "Early Blight",
        "scientific_name": "Alternaria solani",
        "is_healthy": False,
        "treatments": {
            "Mild": {
                "solution": "Cultural sanitation first: prune lower infected foliage. Preventive option: Copper Oxychloride 50% WP or bio-fungicide Trichoderma harzianum.",
                "dosage": "2.0 g/L water (Copper Oxychloride) or 5.0 g/L (Trichoderma) subject to local product label.",
                "method": "Targeted spray on lower canopy leaves; ensure complete coverage.",
                "frequency": "Every 10–12 days upon earliest lesion sighting during humid periods.",
                "measures": [
                    "Prune and safely destroy lower leaves touching the soil.",
                    "Apply clean straw or plastic mulch to prevent rain-splash spore transmission.",
                    "Avoid overhead irrigation to minimize leaf wetness duration."
                ],
                "supporting_source": "UC IPM Pest Management Guidelines: Tomato (UC ANR Publication 3470)",
                "evidence_quote": "Pruning lower leaves and applying protective copper fungicides prevents Alternaria solani canopy escalation.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 3,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M01 (Inorganic Copper)",
                "professional_confirmation_required": True
            },
            "Moderate": {
                "solution": "Cultural leaf removal combined with broad-spectrum protectant: Mancozeb 75% WP or Chlorothalonil 75% WP.",
                "dosage": "2.0 - 2.5 g per litre of clean water as verified on local label.",
                "method": "Thorough coverage of both upper and lower leaf surfaces.",
                "frequency": "Once every 7–10 days during warm, humid conditions.",
                "measures": [
                    "Remove and bag infected foliage before spraying; do not compost blighted tissue.",
                    "Ensure trellis spacing of at least 60 cm for cross-ventilation.",
                    "Discontinue sprinkler irrigation immediately."
                ],
                "supporting_source": "TNAU Agritech Portal — Crop Protection: Tomato Early Blight Management",
                "evidence_quote": "Mancozeb 75% WP at 2 g/L provides effective protective control against Alternaria solani foliar spread.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M03 (Dithiocarbamate) / FRAC M05 (Chloronitrile)",
                "professional_confirmation_required": True
            },
            "Severe": {
                "solution": "Integrated canopy sanitation plus penetrant/translaminar option: Difenoconazole 25% EC or Azoxystrobin + Difenoconazole blend.",
                "dosage": "0.5 - 1.0 ml per litre of water as indicated by local label; never exceed label rate.",
                "method": "Targeted canopy mist with calibrated equipment; alternate modes of action.",
                "frequency": "Every 7–10 days; strictly alternate with contact fungicides to prevent resistance.",
                "measures": [
                    "Rogue out severely collapsed, non-productive vines to preserve surrounding rows.",
                    "Rotate to non-solanaceous crops for a minimum of 2–3 seasons.",
                    "Sanitize all staking posts and ties with 10% bleach solution after harvest."
                ],
                "supporting_source": "ICAR-IIHR Tomato Disease Management Guidelines",
                "evidence_quote": "Alternating FRAC 3 and FRAC 11 chemistry with contact multisite fungicides prevents rapid resistance buildup in Alternaria.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC 3 (Triazoles) + FRAC 11 (QoI)",
                "professional_confirmation_required": True
            }
        },
        "sources": [
            {"name": "UC IPM — Tomato Early Blight", "url": "https://ipm.ucanr.edu/agriculture/tomato/early-blight/", "type": "University IPM guidance"},
            {"name": "TNAU — Tomato Early Blight Management", "url": "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", "type": "Agricultural extension"}
        ]
    },
    "Tomato___Late_blight": {
        "crop": "Tomato",
        "disease": "Late Blight",
        "scientific_name": "Phytophthora infestans",
        "is_healthy": False,
        "treatments": {
            "Mild": {
                "solution": "Prophylactic contact fungicide before rain events: Mancozeb 75% WP or Copper Hydroxide 77% WP.",
                "dosage": "2.0 - 2.5 g per litre of water per approved label instructions.",
                "method": "Full prophylactic foliar spray covering both leaf surfaces before forecasted rain.",
                "frequency": "Every 7 days during cool (15–22°C), high-humidity periods.",
                "measures": [
                    "Scout lower canopy and leaf tips daily during overcast, foggy, or dewy weather.",
                    "Eliminate volunteer tomato and potato plants within 500 metres of the field."
                ],
                "supporting_source": "UC IPM Pest Management Guidelines: Tomato Late Blight (Phytophthora infestans)",
                "evidence_quote": "Preventive applications of copper or dithiocarbamates prior to infection periods provide crucial protection.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 5,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M03 / FRAC M01",
                "professional_confirmation_required": True
            },
            "Moderate": {
                "solution": "Curative and translaminar blend option: Cymoxanil 8% + Mancozeb 64% WP or Dimethomorph 50% WP.",
                "dosage": "2.0 - 2.5 g/L (Cymoxanil+Mancozeb) or 1.0 g/L (Dimethomorph) per label instructions.",
                "method": "Fine mist spray ensuring complete underside leaf wetting.",
                "frequency": "Every 5–7 days while conditions favor sporulation.",
                "measures": [
                    "Immediately destroy infected leaves in sealed bags off-field.",
                    "Ensure rapid field furrow drainage to prevent standing surface water."
                ],
                "supporting_source": "ICAR — Indian Horticulture Tomato Late Blight Advisory",
                "evidence_quote": "Translaminar oomyceticides arrest mycelial penetration when applied within 48 hours of initial infection.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC 27 (Cyanoacetamide-oxime) + FRAC M03 / FRAC 40 (CAA)",
                "professional_confirmation_required": True
            },
            "Severe": {
                "solution": "Targeted oomycete management: Metalaxyl-M 4% + Mancozeb 64% WP or Mandipropamid 23.4% SC option.",
                "dosage": "2.5 g/L (Metalaxyl blend) or 0.8 ml/L (Mandipropamid) per registered label.",
                "method": "Whole-canopy thorough spray; rotate chemistries to prevent phenylamide resistance.",
                "frequency": "Every 5–7 days until active lesions sporulate no longer; max 2 sequential applications.",
                "measures": [
                    "Never compost late-blight infected vines; burn or deep-bury.",
                    "Rogue collapsed plants immediately to stop airborne sporangia production.",
                    "Destroy cull piles and potato volunteers across the farm perimeter."
                ],
                "supporting_source": "FAO / CABI Plantwise Pest Management Decision Guide: Tomato Late Blight",
                "evidence_quote": "Limit phenylamides to max two applications per season mixed with multisite protectant to avoid resistance.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 48,
                "resistance_group": "FRAC 4 (PA) + FRAC M03 / FRAC 40",
                "professional_confirmation_required": True
            }
        },
        "sources": [
            {"name": "UC IPM — Tomato Late Blight", "url": "https://ipm.ucanr.edu/agriculture/tomato/late-blight/", "type": "University IPM guidance"},
            {"name": "ICAR — Management of Late Blight in Solanaceous Crops", "url": "https://epubs.icar.org.in/index.php/IndHort/article/view/164935", "type": "Research publication"}
        ]
    },
    "Tomato___Bacterial_spot": {
        "crop": "Tomato",
        "disease": "Bacterial Spot",
        "scientific_name": "Xanthomonas perforans / Xanthomonas vesicatoria",
        "is_healthy": False,
        "treatments": {
            "Mild": {
                "solution": "Cultural sanitation first: keep foliage completely dry. Preventive option: Copper Hydroxide 77% WP or bio-bactericide Bacillus amyloliquefaciens.",
                "dosage": "1.5 - 2.0 g per litre of water as authorized on label.",
                "method": "Apply solely when plants are dry; never spray when leaves are wet with dew.",
                "frequency": "Every 10 days under warm, overcast conditions.",
                "measures": [
                    "Sanitize pruning shears with 70% isopropyl alcohol between every plant row.",
                    "Never touch or handle tomato plants while wet to prevent bacterial spread.",
                    "Switch exclusively to drip irrigation; eliminate overhead sprinkling."
                ],
                "supporting_source": "UC IPM Pest Management Guidelines: Tomato Bacterial Spot (Xanthomonas spp.)",
                "evidence_quote": "Preventive copper sprays combined with strict avoidance of handling wet foliage suppresses bacterial multiplication.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 1,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M01 (Inorganic Copper) / Bio-bactericide",
                "professional_confirmation_required": True
            },
            "Moderate": {
                "solution": "Copper Hydroxide or Copper Oxychloride combined with Mancozeb (tank mix increases copper ion availability against resistant strains).",
                "dosage": "2.0 g Copper compound + 1.5 g Mancozeb per litre per local label.",
                "method": "Foliar mist covering both adaxial and abaxial surfaces.",
                "frequency": "Every 7–10 days as weather conditions dictate.",
                "measures": [
                    "Remove and destroy severely spotted lower leaves in dry afternoon hours.",
                    "Avoid handling plants during early morning dew.",
                    "Note: Agricultural antibiotics are strictly restricted/prohibited in many jurisdictions; check local laws before considering bactericide options."
                ],
                "supporting_source": "TNAU Agritech Portal — Crop Protection: Bacterial Leaf Spot of Tomato",
                "evidence_quote": "Adding mancozeb to copper sprays enhances efficacy against copper-tolerant Xanthomonas populations.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M01 + FRAC M03",
                "professional_confirmation_required": True
            },
            "Severe": {
                "solution": "Aggressive sanitation and rogueing. Chemical option: Copper tank-mix or registered systemic bactericide under strict local extension guidance only.",
                "dosage": "Use only exact dosage specified on authorized local label after extension confirmation.",
                "method": "Targeted localized treatment; rogue heavily blighted plants.",
                "frequency": "Every 7 days if weather remains rainy and warm.",
                "measures": [
                    "Rogue out and incinerate heavily infected plants to protect uninfected rows.",
                    "Source hot-water-treated certified pathogen-free seeds (50°C for 25 minutes) for the next cycle.",
                    "Rotate away from solanaceous crops for at least 2 years.",
                    "REGULATORY WARNING: Do not apply unregistered antibiotics; consult local agricultural department."
                ],
                "supporting_source": "University of Florida IFAS Extension — Bacterial Spot Management in Tomato",
                "evidence_quote": "Sanitation, resistant varieties, and seed treatment are primary long-term controls; bactericides alone cannot rescue heavily infected fields.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 48,
                "resistance_group": "FRAC M01 / Microbial",
                "professional_confirmation_required": True
            }
        },
        "sources": [
            {"name": "UC IPM — Tomato Bacterial Spot", "url": "https://ipm.ucanr.edu/agriculture/tomato/bacterial-spot/", "type": "University IPM guidance"},
            {"name": "TNAU — Tomato Bacterial Spot Extension Advisory", "url": "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", "type": "Agricultural extension"}
        ]
    },
    "Tomato___Leaf_Mold": {
        "crop": "Tomato",
        "disease": "Leaf Mold",
        "scientific_name": "Passalora fulva (syn. Cladosporium fulvum)",
        "is_healthy": False,
        "treatments": {
            "Mild": {
                "solution": "Cultural humidity management first: increase greenhouse ventilation. Preventive option: Sulfur 80% WDG or biological Bacillus subtilis.",
                "dosage": "2.0 g/L (Sulfur) or per biological manufacturer label.",
                "method": "Direct mist under leaf undersides where fungal mycelium develops.",
                "frequency": "Every 10 days.",
                "measures": [
                    "Increase ventilation to maintain relative humidity strictly below 85%.",
                    "Space plants 50–60 cm apart to ensure airflow throughout greenhouse/field canopy.",
                    "Prune lower foliage suckers to promote light penetration."
                ],
                "supporting_source": "UC IPM Pest Management Guidelines: Tomato Leaf Mold",
                "evidence_quote": "Relative humidity below 85% prevents Passalora fulva conidial germination; ventilation is primary defense.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 1,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M02 (Inorganic Sulfur) / Bio-fungicide",
                "professional_confirmation_required": True
            },
            "Moderate": {
                "solution": "Ventilation coupled with protective or penetrant fungicide: Copper Hydroxide or Difenoconazole 25% EC.",
                "dosage": "1.5 g/L (Copper) or 0.5 ml/L (Difenoconazole) as approved on label.",
                "method": "Thorough foliar spray focusing on underside of leaves.",
                "frequency": "Every 7–10 days.",
                "measures": [
                    "Ventilate greenhouse sides continuously during high humidity days.",
                    "Strip off severely colonized lower leaves in dry conditions.",
                    "Avoid overhead irrigation."
                ],
                "supporting_source": "TNAU Agritech Portal — Tomato Leaf Mold Control",
                "evidence_quote": "Difenoconazole or copper fungicides applied to the abaxial leaf surface provide protective and curative mold suppression.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC 3 (DMI) / FRAC M01",
                "professional_confirmation_required": True
            },
            "Severe": {
                "solution": "High-volume air-assisted underleaf application: Azoxystrobin + Difenoconazole or Boscalid option.",
                "dosage": "0.8 - 1.0 ml per litre of water per registered label rate.",
                "method": "Targeted under-canopy mist; alternate FRAC groups to prevent resistance.",
                "frequency": "Every 7–10 days; maximum 2 sequential applications of FRAC 11.",
                "measures": [
                    "Remove and destroy heavily blighted leaves; bury away from greenhouse.",
                    "For subsequent seasons, select leaf-mold resistant tomato cultivars (Cf gene resistance).",
                    "Thoroughly steam-clean or disinfect greenhouse structures post-harvest."
                ],
                "supporting_source": "Cornell University Vegetable Pathology — Tomato Leaf Mold Guide",
                "evidence_quote": "Cultivars carrying Cf-resistance genes combined with humidity management offer sustainable management.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC 11 + FRAC 3 / FRAC 7",
                "professional_confirmation_required": True
            }
        },
        "sources": [
            {"name": "UC IPM — Tomato Leaf Mold", "url": "https://ipm.ucanr.edu/agriculture/tomato/leaf-mold/", "type": "University IPM guidance"},
            {"name": "TNAU — Tomato Crop Protection", "url": "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", "type": "Agricultural extension"}
        ]
    },
    "Tomato___Septoria_leaf_spot": {
        "crop": "Tomato",
        "disease": "Septoria Leaf Spot",
        "scientific_name": "Septoria lycopersici",
        "is_healthy": False,
        "treatments": {
            "Mild": {
                "solution": "Prune lower infected foliage. Preventive option: Chlorothalonil 75% WP or Copper Oxychloride 50% WP.",
                "dosage": "2.0 g per litre of water as indicated on product label.",
                "method": "Foliar spray targeted from ground upward covering lower leaf tiers.",
                "frequency": "Every 10 days upon seeing earliest black fleck lesions.",
                "measures": [
                    "Strip off lowest 30 cm of leaves touching the soil.",
                    "Install organic straw mulch or black plastic to stop fungal splash from infested soil debris.",
                    "Avoid overhead sprinkler irrigation."
                ],
                "supporting_source": "UC IPM Pest Management Guidelines: Tomato Septoria Leaf Spot",
                "evidence_quote": "Removing lower leaves and preventing soil splash with mulching stops Septoria inoculum from reaching the upper canopy.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 3,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M05 / FRAC M01",
                "professional_confirmation_required": True
            },
            "Moderate": {
                "solution": "Broad-spectrum multisite protectant: Mancozeb 75% WP or Azoxystrobin 23% SC option.",
                "dosage": "2.0 - 2.5 g Mancozeb or 1.0 ml Azoxystrobin per litre per label.",
                "method": "Foliar coverage emphasizing lower and middle canopy.",
                "frequency": "Every 7–10 days during rainy or overcast spells.",
                "measures": [
                    "Collect fallen infected leaves and dispose off-site; do not plow under in place.",
                    "Keep weeds under control around tomato beds to improve air circulation."
                ],
                "supporting_source": "TNAU Agritech Portal — Septoria Leaf Spot of Tomato",
                "evidence_quote": "Mancozeb foliar applications at 7–10 day intervals protect emerging leaves from secondary conidial infection.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M03 / FRAC 11",
                "professional_confirmation_required": True
            },
            "Severe": {
                "solution": "Integrated canopy sanitation plus systemic option: Pyraclostrobin or Difenoconazole blend.",
                "dosage": "0.8 - 1.0 ml per litre of water per registered label; observe resistance limits.",
                "method": "Full crop foliar coverage with calibrated spray equipment.",
                "frequency": "Every 7 days; alternate FRAC classes strictly.",
                "measures": [
                    "Rogue heavily defoliated lower vines.",
                    "Execute deep tillage after harvest to bury fungal pycnidia residue.",
                    "Enforce strict 2 to 3-year crop rotation avoiding solanaceous plants."
                ],
                "supporting_source": "Purdue University Extension — Septoria Leaf Spot Management",
                "evidence_quote": "Crop rotation for 2–3 years away from solanaceous hosts reduces soil-borne Septoria inoculum significantly.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC 11 / FRAC 3",
                "professional_confirmation_required": True
            }
        },
        "sources": [
            {"name": "TNAU — Septoria Leaf Spot Advisory", "url": "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", "type": "Agricultural extension"},
            {"name": "UC IPM — Septoria Leaf Spot", "url": "https://ipm.ucanr.edu/agriculture/tomato/", "type": "University IPM guidance"}
        ]
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "crop": "Tomato",
        "disease": "Two-spotted Spider Mite",
        "scientific_name": "Tetranychus urticae",
        "is_healthy": False,
        "treatments": {
            "Mild": {
                "solution": "Water jet washing plus biological/botanical option: Neem Seed Kernel Extract (NSKE 5%) or Horticultural Mineral Oil.",
                "dosage": "5.0 ml per litre of water thoroughly emulsified.",
                "method": "High-pressure foliar wash directed strictly at leaf undersides.",
                "frequency": "2 sprays spaced 5 days apart to interrupt mite hatching cycles.",
                "measures": [
                    "Wash foliage undersides with pressurized water jets to dislodge webbing and mites.",
                    "Eliminate surrounding dry dusty conditions along field borders via perimeter wetting.",
                    "Encourage natural predatory mites (Phytoseiidae) by minimizing broad-spectrum pyrethroids."
                ],
                "supporting_source": "UC IPM Pest Management Guidelines: Tomato Spider Mites",
                "evidence_quote": "Overhead misting or water washing breaks mite webbing and reduces populations; neem acts as oviposition deterrent.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 1,
                "re_entry_interval_hours": 12,
                "resistance_group": "Botanical / Bio-acaricide",
                "professional_confirmation_required": True
            },
            "Moderate": {
                "solution": "Biological biocontrol or selective acaricide: Spiromesifen 22.9% SC or Abamectin 1.9% EC option.",
                "dosage": "0.8 - 1.0 ml Spiromesifen per litre of water per label specifications.",
                "method": "Fine mist nozzle directed specifically at abaxial leaf surfaces.",
                "frequency": "Every 7–10 days; max 2 applications per season.",
                "measures": [
                    "Release predatory mites (Phytoseiulus persimilis or Neoseiulus californicus) in greenhouse settings.",
                    "Eradicate alternative broadleaf weed hosts (e.g., Amaranthus, Chenopodium) harboring mite colonies."
                ],
                "supporting_source": "TNAU Agritech Portal — Two-Spotted Spider Mite Management",
                "evidence_quote": "Spiromesifen inhibits lipid biosynthesis in spider mite nymphs and provides selective knockdown.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 3,
                "re_entry_interval_hours": 24,
                "resistance_group": "IRAC 23 (Tetronic/tetramic acid) / IRAC 6 (Avermectins)",
                "professional_confirmation_required": True
            },
            "Severe": {
                "solution": "Canopy wash plus selective acaricide rotation: Bifenazate 43.2% SC or Fenpyroximate 5% EC.",
                "dosage": "0.5 - 1.0 ml per litre of water as authorized on registered label.",
                "method": "Complete high-volume canopy drench covering dense webbing.",
                "frequency": "2 sprays spaced 7 days apart; alternate IRAC modes of action strictly.",
                "measures": [
                    "Cut and safely remove heavily webbed, bronzed foliage before spraying.",
                    "Avoid unnecessary organophosphate or synthetic pyrethroid applications which flare spider mite outbreaks.",
                    "Maintain soil moisture to reduce drought-induced plant susceptibility."
                ],
                "supporting_source": "University of Florida IFAS Extension — Two-Spotted Spider Mites in Tomato",
                "evidence_quote": "Acaricide resistance evolves rapidly in Tetranychus; strict single-season chemistry rotation is mandatory.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 3,
                "re_entry_interval_hours": 24,
                "resistance_group": "IRAC 20D (Bifenazate) / IRAC 21A (METI acaricides)",
                "professional_confirmation_required": True
            }
        },
        "sources": [
            {"name": "UC IPM — Tomato Spider Mites", "url": "https://ipm.ucanr.edu/agriculture/tomato/spider-mites/", "type": "University IPM guidance"},
            {"name": "TNAU — Tomato Pest Management Advisory", "url": "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", "type": "Agricultural extension"}
        ]
    },
    "Tomato___Target_Spot": {
        "crop": "Tomato",
        "disease": "Target Spot",
        "scientific_name": "Corynespora cassiicola",
        "is_healthy": False,
        "treatments": {
            "Mild": {
                "solution": "Cultural canopy management: prune lower foliage and optimize nitrogen. Preventive option: Copper Oxychloride 50% WP or Chlorothalonil 75% WP.",
                "dosage": "2.0 g per litre of water per label instructions.",
                "method": "Protective foliar mist covering entire foliage uniformly.",
                "frequency": "Every 10–12 days upon spotting concentric zonate leaf lesions.",
                "measures": [
                    "Avoid excessive nitrogen fertilizer applications which promote excessively lush, dense canopy.",
                    "Stake and trellis vines to ensure 50–60 cm ground clearance.",
                    "Maintain sub-canopy drip irrigation exclusively."
                ],
                "supporting_source": "UC IPM Pest Management Guidelines: Tomato Target Spot (Corynespora cassiicola)",
                "evidence_quote": "Preventive chlorothalonil or copper applications reduce early Corynespora lesion development on lower leaves.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 3,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M01 / FRAC M05",
                "professional_confirmation_required": True
            },
            "Moderate": {
                "solution": "Canopy thinning plus broad-spectrum fungicide: Mancozeb 75% WP or Boscalid + Pyraclostrobin blend.",
                "dosage": "2.0 g Mancozeb or 1.0 g Boscalid mix per litre per approved label.",
                "method": "Even foliar coverage with particular attention to inner lower canopy.",
                "frequency": "Every 7–10 days during warm, humid conditions.",
                "measures": [
                    "Prune diseased leaves during dry afternoon hours and destroy off-field.",
                    "Ensure adequate row spacing to accelerate canopy drying after rain."
                ],
                "supporting_source": "TNAU Agritech Portal — Tomato Target Spot Advisory",
                "evidence_quote": "Mancozeb or SDHI combinations provide moderate curative and protective control against Target Spot.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M03 / FRAC 7 + FRAC 11",
                "professional_confirmation_required": True
            },
            "Severe": {
                "solution": "Canopy sanitation plus translaminar/systemic option: Fluopyram + Trifloxystrobin or Difenoconazole blend.",
                "dosage": "0.5 - 0.8 ml per litre of water per approved product label.",
                "method": "High-pressure motorized knapsack spray; ensure thorough leaf penetration.",
                "frequency": "Every 7–10 days; observe FRAC limits to prevent SDHI resistance.",
                "measures": [
                    "Clear and incinerate all crop debris immediately post-harvest.",
                    "Practice minimum 2-year crop rotation avoiding solanaceous, cucurbit, or cotton crops.",
                    "Scout adjacent crops as Corynespora has a broad host range."
                ],
                "supporting_source": "University of Florida IFAS — Target Spot of Tomato Management",
                "evidence_quote": "Rotating SDHI (FRAC 7) fungicides with protectants is essential due to documented Corynespora resistance risks.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC 7 + FRAC 11 / FRAC 3",
                "professional_confirmation_required": True
            }
        },
        "sources": [
            {"name": "UC IPM — Tomato Diseases", "url": "https://ipm.ucanr.edu/agriculture/tomato/", "type": "University IPM guidance"},
            {"name": "TNAU — Tomato Crop Protection", "url": "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", "type": "Agricultural extension"}
        ]
    },
    "Tomato___Tomato_mosaic_virus": {
        "crop": "Tomato",
        "disease": "Tomato Mosaic Virus (ToMV)",
        "scientific_name": "Tobamovirus (Mechanically transmitted)",
        "is_healthy": False,
        "treatments": {
            "Mild": {
                "solution": "No chemical pesticide cures plant viruses. Strict sanitation: wash hands/tools with 20% nonfat dry milk or soap.",
                "dosage": "100 g skim milk powder per litre water (tool/seed dip) or standard disinfectant.",
                "method": "Dip tools and wash hands before entering field; do not smoke tobacco near plants.",
                "frequency": "Continuous sanitation during all pruning, staking, and harvesting operations.",
                "measures": [
                    "Strictly prohibit tobacco smoking, dipping, or handling in or near tomato plots (tobacco harbors tobamoviruses).",
                    "Wash hands thoroughly with soap or 20% nonfat milk solution before touching foliage.",
                    "Sanitize pruning knives, shears, and stakes in 10% trisodium phosphate (TSP) or 20% skim milk."
                ],
                "supporting_source": "UC IPM Pest Management Guidelines: Tomato Mosaic Virus (Tobamovirus)",
                "evidence_quote": "Milk proteins and trisodium phosphate neutralize mechanical transmission of Tobamoviruses during handling.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Sanitation and certified seed protocol (No chemical curative)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 0,
                "re_entry_interval_hours": 0,
                "resistance_group": "Sanitation / Biosecurity",
                "professional_confirmation_required": True
            },
            "Moderate": {
                "solution": "Immediate rogueing of symptomatic mottled plants; sanitize surrounding rows and apply balanced potassium/zinc to support plant vigor.",
                "dosage": "Foliar micronutrient solution (Zn, B, K) per soil/tissue test recommendation.",
                "method": "Gently bag and uproot symptomatic plants; spray vigor booster on remaining healthy plants.",
                "frequency": "Scout and rogue twice weekly.",
                "measures": [
                    "Carefully place a plastic bag over infected plants before pulling to prevent contact with healthy neighbors.",
                    "Uproot and deeply bury or incinerate symptomatic plants immediately.",
                    "Disinfect boots and hands after rogueing before re-entering healthy fields."
                ],
                "supporting_source": "TNAU Agritech Portal — Tomato Mosaic Virus Management",
                "evidence_quote": "Rogueing infected plants early arrests secondary mechanical spread across tomato rows.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Cultural rogueing protocol",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 0,
                "re_entry_interval_hours": 0,
                "resistance_group": "Cultural / Plant Nutrition",
                "professional_confirmation_required": True
            },
            "Severe": {
                "solution": "Total rogueing of infected patch. Enforce strict post-harvest biosecurity and seed certification for subsequent cycles.",
                "dosage": "N/A - Chemical sprays are completely ineffective against established virus infection.",
                "method": "Complete quarantine and physical eradication of affected plot.",
                "frequency": "Immediate field quarantine.",
                "measures": [
                    "Quarantine plot from machinery movement to prevent sap-mediated mechanical spread.",
                    "For subsequent seasons, purchase certified virus-free seeds treated with dry heat (70°C for 4 days).",
                    "Select ToMV-resistant tomato varieties carrying the Tm-2 or Tm-2^2 resistance alleles.",
                    "Rotate to non-host monocot crops (maize, sorghum) for at least 1–2 seasons."
                ],
                "supporting_source": "CABI Plantwise Knowledge Bank — Tomato Mosaic Virus Advisory",
                "evidence_quote": "Use of certified pathogen-tested seed and resistant cultivars (Tm-2^2 gene) provides the only reliable long-term control.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Resistant cultivar and biosecurity protocol",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 0,
                "re_entry_interval_hours": 0,
                "resistance_group": "Host-Plant Resistance (Tm-2^2)",
                "professional_confirmation_required": True
            }
        },
        "sources": [
            {"name": "UC IPM — Tomato Mosaic Virus Management", "url": "https://ipm.ucanr.edu/agriculture/tomato/diseases-virus-symptoms-you-may-see/", "type": "University IPM guidance"},
            {"name": "TNAU — Tomato Viral Disease Resources", "url": "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", "type": "Agricultural extension"}
        ]
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "crop": "Tomato",
        "disease": "Tomato Yellow Leaf Curl Virus (TYLCV)",
        "scientific_name": "Begomovirus (Whitefly-transmitted by Bemisia tabaci)",
        "is_healthy": False,
        "treatments": {
            "Mild": {
                "solution": "Whitefly vector exclusion and monitoring first: install yellow sticky traps and nursery 50-mesh insect netting. Botanical option: Neem oil (10,000 ppm).",
                "dosage": "3.0 - 5.0 ml Neem oil per litre of water per manufacturer instructions.",
                "method": "Foliar mist directed at tender shoot tips and abaxial leaf surfaces at dawn.",
                "frequency": "Every 7–10 days upon seeing early whiteflies.",
                "measures": [
                    "Install 15–20 yellow sticky cards per acre to detect whitefly vector arrival early.",
                    "Enclose seedling nursery beds with 50-mesh nylon insect netting to prevent early seedling infection.",
                    "Rogue out stunted, upward-cupping seedlings before field transplanting."
                ],
                "supporting_source": "UC IPM Pest Management Guidelines: Tomato Yellow Leaf Curl",
                "evidence_quote": "50-mesh insect exclusion screens in nurseries and yellow sticky traps reduce whitefly colonization dramatically.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 1,
                "re_entry_interval_hours": 12,
                "resistance_group": "Botanical / Physical Exclusion",
                "professional_confirmation_required": True
            },
            "Moderate": {
                "solution": "Rogue symptomatic plants immediately. Vector control option: Spiromesifen 22.9% SC or Pyriproxyfen 10% EC for whitefly nymph/egg suppression.",
                "dosage": "1.0 ml Spiromesifen per litre of water per approved label.",
                "method": "Targeted underside spray on newly emerging canopy foliage.",
                "frequency": "Every 7–10 days; alternate modes of action to manage whitefly resistance.",
                "measures": [
                    "Immediately uproot and destroy stunted, curling plants; they serve as permanent virus reservoirs.",
                    "Eradicate alternative solanaceous and malvaceous weeds (e.g., Datura, Solanum nigrum) along field margins.",
                    "Avoid planting new tomato fields downwind from older, infested tomato or cotton fields."
                ],
                "supporting_source": "TNAU Agritech Portal — Tomato Leaf Curl Virus Management",
                "evidence_quote": "Rogueing infected plants within first 30 days and controlling whitefly nymphs delays epidemic spread.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 3,
                "re_entry_interval_hours": 24,
                "resistance_group": "IRAC 23 / IRAC 7C",
                "professional_confirmation_required": True
            },
            "Severe": {
                "solution": "Rogue non-productive plants. Vector management option: Diafenthiuron 50% WP or Cyantraniliprole 10.26% OD under local extension guidance.",
                "dosage": "1.0 g Diafenthiuron or 1.8 ml Cyantraniliprole per litre per label instructions.",
                "method": "Thorough systemic foliar spray targeting whitefly hiding locations.",
                "frequency": "Every 7–10 days; strictly rotate chemical classes.",
                "measures": [
                    "Uproot severely stunted, non-fruiting plants to minimize vector acquisition.",
                    "For upcoming seasons, select certified TYLCV-resistant hybrid tomato cultivars (carrying Ty-1, Ty-3 genes).",
                    "Maintain a mandatory 2-month host-free crop break before the next solanaceous cycle."
                ],
                "supporting_source": "FAO / AVRDC — Tomato Yellow Leaf Curl Virus Disease Management Guide",
                "evidence_quote": "Planting Ty-gene resistant tomato cultivars is the single most effective long-term defense against TYLCV.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Tomato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 5,
                "re_entry_interval_hours": 24,
                "resistance_group": "IRAC 12A / IRAC 28 (Diamides)",
                "professional_confirmation_required": True
            }
        },
        "sources": [
            {"name": "UC IPM — Tomato Yellow Leaf Curl", "url": "https://ipm.ucanr.edu/agriculture/tomato/tomato-yellow-leaf-curl/", "type": "University IPM guidance"},
            {"name": "TNAU — Tomato Leaf Curl Disease Management", "url": "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", "type": "Agricultural extension"}
        ]
    },

    # ------------------ POTATO (3 CLASSES) ------------------
    "Potato___healthy": {
        "crop": "Potato",
        "disease": "Healthy",
        "scientific_name": "Solanum tuberosum",
        "is_healthy": True,
        "treatments": {
            "Healthy": {
                "solution": "No fungicide or bactericide required. Maintain regular ridge earthing up and balanced potassium nutrition.",
                "dosage": "Balanced NPK and potassium sulfate during tuber initiation as per soil testing.",
                "method": "Furrow or drip irrigation without flooding the top ridge crests.",
                "frequency": "Weekly field scouting for early blight lesions or aphids.",
                "measures": [
                    "Keep tuber ridges well earthed up to protect developing tubers from light greening and tuber moth.",
                    "Maintain uniform soil moisture during the critical tuber bulking period.",
                    "Scout weekly for early foliage blight symptoms or aphid vectors."
                ],
                "supporting_source": "ICAR-CPRI (Central Potato Research Institute) Package of Practices",
                "evidence_quote": "Earthing up ridges and balanced potassium nutrition protect tuber health and optimize yield.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Potato",
                "registration_status": "Standard cultural maintenance",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 0,
                "re_entry_interval_hours": 0,
                "resistance_group": "None / Cultural",
                "professional_confirmation_required": False
            }
        },
        "sources": [
            {"name": "UC IPM — Potato Pest Management Guidelines", "url": "https://ipm.ucanr.edu/agriculture/potato/", "type": "University IPM guidance"},
            {"name": "TNAU — Potato Crop Management Guide", "url": "https://agritech.tnau.ac.in/horticulture/horti_vegetables_potato.html", "type": "Agricultural extension"}
        ]
    },
    "Potato___Early_blight": {
        "crop": "Potato",
        "disease": "Early Blight",
        "scientific_name": "Alternaria solani",
        "is_healthy": False,
        "treatments": {
            "Mild": {
                "solution": "Balanced nutrition to avoid senescence stress. Preventive option: Mancozeb 75% WP or Propineb 70% WP protectant.",
                "dosage": "2.0 g per litre of water per approved product label.",
                "method": "Even foliar coverage across upper and lower canopy surfaces.",
                "frequency": "Every 10–12 days upon seeing earliest dark concentric spots.",
                "measures": [
                    "Avoid nitrogen and potassium deficiency stress which predisposes older foliage to Alternaria attack.",
                    "Maintain uniform soil moisture; avoid drought stress followed by heavy watering."
                ],
                "supporting_source": "TNAU Agritech Portal — Potato Early Blight Management",
                "evidence_quote": "Maintaining plant vigor through balanced nitrogen/potassium and applying protectant mancozeb prevents early defoliation.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Potato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M03 (Dithiocarbamates)",
                "professional_confirmation_required": True
            },
            "Moderate": {
                "solution": "Canopy protection with broad-spectrum/penetrant option: Chlorothalonil 75% WP or Difenoconazole 25% EC.",
                "dosage": "2.0 g Chlorothalonil or 0.5 ml Difenoconazole per litre per label.",
                "method": "Complete upper/lower foliar coverage with calibrated sprayer.",
                "frequency": "Every 7–10 days during warm, humid conditions.",
                "measures": [
                    "Kill vines (dehaulming) 10–14 days prior to harvest to toughen tuber skins and prevent spore contact.",
                    "Do not harvest when vines or soil are wet."
                ],
                "supporting_source": "UC IPM Pest Management Guidelines: Potato Early Blight",
                "evidence_quote": "Difenoconazole or chlorothalonil foliar applications protect middle and upper canopy leaves during tuber bulking.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Potato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M05 / FRAC 3 (DMI)",
                "professional_confirmation_required": True
            },
            "Severe": {
                "solution": "Integrated foliage management plus combination option: Azoxystrobin 18.2% + Difenoconazole 11.4% SC or Boscalid.",
                "dosage": "1.0 ml per litre of water as indicated on registered product label.",
                "method": "Motorized high-pressure canopy spray with cone nozzles.",
                "frequency": "Every 7 days; max 2 consecutive applications before rotating FRAC chemistry.",
                "measures": [
                    "Execute early dehaulming if foliage is heavily damaged to protect tubers from fungal infection.",
                    "Maintain a strict 2-year crop rotation with non-solanaceous crops (maize, legumes).",
                    "Store harvested tubers at 10–13°C for 2 weeks to promote wound healing before long-term cold storage."
                ],
                "supporting_source": "ICAR-CPRI Advisory on Foliar Blights of Potato",
                "evidence_quote": "Combination fungicides alternating between FRAC 3 and FRAC 11 manage severe Alternaria infections.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Potato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 14,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC 11 + FRAC 3",
                "professional_confirmation_required": True
            }
        },
        "sources": [
            {"name": "TNAU — Potato Early Blight Advisory", "url": "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_potato_2.html", "type": "Agricultural extension"},
            {"name": "UC IPM — Potato Early Blight", "url": "https://ipm.ucanr.edu/agriculture/potato/early-blight/", "type": "University IPM guidance"}
        ]
    },
    "Potato___Late_blight": {
        "crop": "Potato",
        "disease": "Late Blight",
        "scientific_name": "Phytophthora infestans",
        "is_healthy": False,
        "treatments": {
            "Mild": {
                "solution": "High soil ridging to protect tubers. Prophylactic option: Mancozeb 75% WP or Propineb 70% WP spray.",
                "dosage": "2.0 - 2.5 g per litre of water per registered label.",
                "method": "Full canopy spray upon weather forecasting warnings of blight conditions.",
                "frequency": "Every 7 days in cool (12–18°C), cloudy, overcast, or foggy weather.",
                "measures": [
                    "Ensure high soil ridging around tuber hills to prevent motile zoospores from washing down into tubers.",
                    "Scout low-lying or shaded portions of the field daily during overcast periods."
                ],
                "supporting_source": "ICAR-CPRI Late Blight Forecasting and Management Guidelines",
                "evidence_quote": "High ridging creates a physical soil barrier against zoospore tuber infection; prophylactic mancozeb halts foliar germination.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Potato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M03",
                "professional_confirmation_required": True
            },
            "Moderate": {
                "solution": "Translaminar oomyceticide option: Cymoxanil 8% + Mancozeb 64% WP or Dimethomorph 50% WP.",
                "dosage": "2.5 g Cymoxanil+Mancozeb or 1.0 g Dimethomorph per litre per label.",
                "method": "Full canopy drench before rainfall events; cover leaf undersides.",
                "frequency": "Every 5–7 days while conditions favor sporulation.",
                "measures": [
                    "Destroy all volunteer potato plants and cull piles around field boundaries.",
                    "Improve field furrow drainage to prevent standing water."
                ],
                "supporting_source": "TNAU Agritech Portal — Potato Late Blight Control",
                "evidence_quote": "Cymoxanil provides 24–48 hours kickback curative action when applied at initial water-soaked lesion appearance.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Potato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC 27 + FRAC M03 / FRAC 40",
                "professional_confirmation_required": True
            },
            "Severe": {
                "solution": "Immediate dehaulming (vine cutting) to protect tubers. Targeted option: Metalaxyl-M + Mancozeb or Mandipropamid 23.4% SC.",
                "dosage": "2.5 g (Metalaxyl blend) or 0.8 ml (Mandipropamid) per litre per label.",
                "method": "Emergency whole-field protective spray; strictly adhere to application caps.",
                "frequency": "Every 5–7 days; max 2 applications of Metalaxyl per crop season.",
                "measures": [
                    "Perform haulm cutting (dehaulming) immediately if foliage is >50% blighted to stop zoospore wash into tubers.",
                    "Wait minimum 14 days after dehaulming before lifting tubers so skin cures and fallen spores die.",
                    "Do not harvest during wet soil conditions; sort out and destroy blighted tubers before storage."
                ],
                "supporting_source": "CABI Plantwise Knowledge Bank — Potato Late Blight Guide",
                "evidence_quote": "Dehaulming terminates foliar sporulation and protects tubers; wait 2 weeks before harvest to ensure tuber skin set.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Potato",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 14,
                "re_entry_interval_hours": 48,
                "resistance_group": "FRAC 4 + FRAC M03 / FRAC 40",
                "professional_confirmation_required": True
            }
        },
        "sources": [
            {"name": "TNAU — Potato Late Blight Advisory", "url": "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_potato_1.html", "type": "Agricultural extension"},
            {"name": "ICAR — Potato Late Blight Management", "url": "https://epubs.icar.org.in/index.php/IndHort/article/view/102049", "type": "Research publication"}
        ]
    },

    # ------------------ BELL PEPPER (2 CLASSES) ------------------
    "Pepper,_bell___healthy": {
        "crop": "Bell Pepper",
        "disease": "Healthy",
        "scientific_name": "Capsicum annuum",
        "is_healthy": True,
        "treatments": {
            "Healthy": {
                "solution": "No chemical treatment required. Maintain proper staking, drip irrigation, and balanced calcium nutrition.",
                "dosage": "Calcium nitrate fertigation to prevent physiological blossom end rot.",
                "method": "Sub-surface drip irrigation; avoid canopy wetting.",
                "frequency": "Weekly field inspection.",
                "measures": [
                    "Maintain stable root zone moisture to prevent moisture fluctuations and blossom end rot.",
                    "Support branches with string trellising to bear heavy fruit loads without branch snapping.",
                    "Scout weekly for signs of bacterial leaf spot, thrips, or aphids."
                ],
                "supporting_source": "UC IPM Pest Management Guidelines: Peppers (UC ANR Publication 3445)",
                "evidence_quote": "Uniform irrigation and calcium management maintain leaf health and fruit quality in bell pepper.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Bell Pepper",
                "registration_status": "Standard cultural maintenance",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 0,
                "re_entry_interval_hours": 0,
                "resistance_group": "None / Cultural",
                "professional_confirmation_required": False
            }
        },
        "sources": [
            {"name": "UC IPM — Pepper Crop Management", "url": "https://ipm.ucanr.edu/agriculture/peppers/", "type": "University IPM guidance"},
            {"name": "TNAU — Chillies and Capsicum Production Guide", "url": "https://agritech.tnau.ac.in/horticulture/horti_vegetables_capsicum.html", "type": "Agricultural extension"}
        ]
    },
    "Pepper,_bell___Bacterial_spot": {
        "crop": "Bell Pepper",
        "disease": "Bacterial Spot",
        "scientific_name": "Xanthomonas euvesicatoria",
        "is_healthy": False,
        "treatments": {
            "Mild": {
                "solution": "Cultural sanitation first: keep foliage completely dry. Preventive option: Copper Hydroxide 77% WP or bio-bactericide Bacillus subtilis.",
                "dosage": "1.5 - 2.0 g per litre of water per product label.",
                "method": "Spray solely when plants are completely dry; never spray during wet morning dew.",
                "frequency": "Every 10 days during warm, overcast weather.",
                "measures": [
                    "Strictly avoid overhead sprinkler irrigation; use sub-surface drip exclusively.",
                    "Never enter or work in pepper rows when leaves are wet with rain or morning dew.",
                    "Sanitize pruning knives with 70% alcohol between rows."
                ],
                "supporting_source": "UC IPM Pest Management Guidelines: Peppers Bacterial Spot (Xanthomonas spp.)",
                "evidence_quote": "Preventive copper sprays combined with strictly dry plant handling suppress bacterial dissemination.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Bell Pepper",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 1,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M01 (Inorganic Copper) / Bio-bactericide",
                "professional_confirmation_required": True
            },
            "Moderate": {
                "solution": "Copper Hydroxide combined with Mancozeb (tank mix increases copper availability against tolerant Xanthomonas strains).",
                "dosage": "2.0 g Copper Hydroxide + 1.5 g Mancozeb per litre per local label.",
                "method": "Thorough mist covering both adaxial and abaxial foliage surfaces.",
                "frequency": "Every 7–10 days.",
                "measures": [
                    "Remove and bag fallen spotted leaves in sealed bags off-field.",
                    "Disinfect all harvesting crates and trellising stakes.",
                    "Note: Antibiotic applications are strictly regulated/prohibited in most agricultural jurisdictions; verify local registration."
                ],
                "supporting_source": "TNAU Agritech Portal — Bacterial Leaf Spot of Chilli and Pepper",
                "evidence_quote": "Copper-mancozeb tank mixtures enhance bactericidal efficacy against copper-resistant Xanthomonas field strains.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Bell Pepper",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 24,
                "resistance_group": "FRAC M01 + FRAC M03",
                "professional_confirmation_required": True
            },
            "Severe": {
                "solution": "Sanitation and selective rogueing. Maintain protective copper-mancozeb cover under strict extension guidance; do not rely on unapproved antibiotics.",
                "dosage": "Use exact dosage verified on registered product label; do not overdose.",
                "method": "Targeted localized treatment; rogue collapsed plants.",
                "frequency": "Every 7 days if rainy weather persists.",
                "measures": [
                    "Rogue heavily diseased plants to prevent aerosol bacterial spread to adjacent blocks.",
                    "Select bacterial spot-resistant bell pepper hybrids (carrying Bs2 or Bs3 resistance genes) for future plantings.",
                    "Source certified, hot-water-treated pathogen-free seeds (50°C for 25 minutes).",
                    "Enforce strict 2-year crop rotation away from peppers, tomatoes, and eggplants."
                ],
                "supporting_source": "University of Florida IFAS Extension — Bacterial Spot of Pepper Management",
                "evidence_quote": "Genetic resistance (Bs2 gene) and pathogen-free seed are the only sustainable defenses against severe pepper bacterial spot.",
                "applicable_country": "Global / India / USA",
                "applicable_crop": "Bell Pepper",
                "registration_status": "Requires verification with local regulatory authority (e.g., CIB/RC, EPA)",
                "last_reviewed": "2024-11",
                "pre_harvest_interval_days": 7,
                "re_entry_interval_hours": 48,
                "resistance_group": "FRAC M01 + FRAC M03 / Host Resistance (Bs2)",
                "professional_confirmation_required": True
            }
        },
        "sources": [
            {"name": "UC IPM — Bacterial Spot of Peppers", "url": "https://ipm.ucanr.edu/agriculture/peppers/bacterial-spot/", "type": "University IPM guidance"},
            {"name": "TNAU — Bacterial Leaf Spot of Chilli and Pepper", "url": "https://agritech.tnau.ac.in/crop_protection/chilli_diseases_4.html", "type": "Agricultural extension"}
        ]
    }
}


def get_disease_identity(class_name: str) -> Optional[Dict[str, Any]]:
    """Return classification metadata without any stored treatment protocol."""
    class_info = AGRONOMIC_KNOWLEDGE_BASE.get(class_name)
    if not class_info:
        return None
    return {
        "crop": class_info["crop"],
        "disease": class_info["disease"],
        "scientific_name": class_info["scientific_name"],
        "is_healthy": class_info["is_healthy"],
    }


SEVERITY_ALIASES = {
    "low": ["Low", "Mild"],
    "mild": ["Mild", "Low"],
    "medium": ["Medium", "Moderate"],
    "moderate": ["Moderate", "Medium"],
    "high": ["High", "Severe"],
    "severe": ["Severe", "High"],
    "healthy": ["Healthy", "Low", "Mild"],
}


def get_treatment_for(class_name: str, severity_level: str = "Medium") -> Dict[str, Any]:
    """
    Returns disease and severity-specific agronomic recommendations.
    Supports Low (0-20%), Medium (20-50%), High (50-100%) and legacy Mild/Moderate/Severe.
    Raises KeyError if class_name is not in AGRONOMIC_KNOWLEDGE_BASE.
    """
    if class_name not in AGRONOMIC_KNOWLEDGE_BASE:
        raise KeyError(
            f"Unknown class '{class_name}'. Supported classes are: {list(AGRONOMIC_KNOWLEDGE_BASE.keys())}"
        )

    class_info = AGRONOMIC_KNOWLEDGE_BASE[class_name]
    treatments = class_info["treatments"]

    lookup_candidates = SEVERITY_ALIASES.get(severity_level.casefold(), [severity_level])
    treatment_data = None
    for cand in lookup_candidates:
        if cand in treatments:
            treatment_data = treatments[cand]
            break

    if not treatment_data:
        treatment_data = (
            treatments.get(severity_level)
            or treatments.get("Medium")
            or treatments.get("Moderate")
            or treatments.get("Healthy")
            or next(iter(treatments.values()))
        )

    return {
        "crop": class_info["crop"],
        "disease": class_info["disease"],
        "scientific_name": class_info["scientific_name"],
        "is_healthy": class_info["is_healthy"],
        "severity_level": severity_level,
        "solution": treatment_data["solution"],
        "dosage": treatment_data["dosage"],
        "method": treatment_data["method"],
        "frequency": treatment_data["frequency"],
        "measures": treatment_data["measures"],
        "supporting_source": treatment_data.get("supporting_source", ""),
        "evidence_quote": treatment_data.get("evidence_quote", ""),
        "applicable_country": treatment_data.get("applicable_country", "Global"),
        "applicable_crop": treatment_data.get("applicable_crop", class_info["crop"]),
        "registration_status": treatment_data.get("registration_status", "Requires verification"),
        "last_reviewed": treatment_data.get("last_reviewed", "2024-11"),
        "pre_harvest_interval_days": treatment_data.get("pre_harvest_interval_days", 0),
        "re_entry_interval_hours": treatment_data.get("re_entry_interval_hours", 0),
        "resistance_group": treatment_data.get("resistance_group", "None"),
        "professional_confirmation_required": treatment_data.get("professional_confirmation_required", True),
        "sources": class_info["sources"],
        "disclaimer": PESTICIDE_SAFETY_DISCLAIMER
    }
