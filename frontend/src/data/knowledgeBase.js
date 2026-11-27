// Knowledge base for the 15 classes across Tomato (10), Potato (3), and Bell Pepper (2)
export const PLANT_CLASSES = {
  // Tomato (10 classes)
  "Tomato___healthy": {
    crop: "Tomato",
    disease: "Healthy",
    isHealthy: true,
    severityRange: { min: 0, max: 0, defaultLevel: "Healthy", defaultPct: 0 },
    solution: "No fungicide treatment needed. Maintain optimal cultural practices.",
    method: "Drip irrigation, adequate plant spacing (45-60 cm), and mulching.",
    dosage: "Balanced NPK (10:10:10) fertilizer as per soil test.",
    frequency: "Fortnightly preventive inspection.",
    measures: [
      "Maintain regular drip irrigation without wetting foliage.",
      "Prune lower suckers to ensure healthy airflow.",
      "Scout bi-weekly for early pest/pathogen signs."
    ],
    sources: [
      { name: "UC IPM — Tomato Pest Management Guidelines", url: "https://ipm.ucanr.edu/agriculture/tomato/", type: "University IPM guidance" },
      { name: "TNAU — Tomato Crop Protection", url: "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", type: "Agricultural extension" }
    ]
  },
  "Tomato___Early_blight": {
    crop: "Tomato",
    disease: "Early Blight (Alternaria solani)",
    isHealthy: false,
    severityRange: { min: 25, max: 55, defaultLevel: "Moderate", defaultPct: 24.5 },
    solution: "Use Mancozeb 75% WP or Chlorothalonil 75% WP.",
    method: "Spray thoroughly on both upper and lower leaf surfaces.",
    dosage: "2.0 - 2.5 g per litre of clean water.",
    frequency: "Once every 7–10 days during warm, humid conditions.",
    measures: [
      "Remove and destroy lower infected leaves immediately.",
      "Improve air circulation between plants via trellising.",
      "Avoid overhead sprinkler irrigation to prevent leaf wetness.",
      "Practice 3-year crop rotation with non-solanaceous crops."
    ],
    sources: [
      { name: "TNAU — Tomato Disease Resources", url: "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", type: "Agricultural extension" },
      { name: "ICAR — Managing Tomato Early Blight", url: "https://epubs.icar.org.in/index.php/IndHort/article/view/84679", type: "Research publication" }
    ]
  },
  "Tomato___Late_blight": {
    crop: "Tomato",
    disease: "Late Blight (Phytophthora infestans)",
    isHealthy: false,
    severityRange: { min: 45, max: 80, defaultLevel: "Severe", defaultPct: 65 },
    solution: "Apply Metalaxyl + Mancozeb (Ridomil MZ) or Cymoxanil.",
    method: "Targeted foliar spray covering entire canopy before rain spells.",
    dosage: "2.5 g per litre of water.",
    frequency: "Every 5–7 days in cool, wet weather.",
    measures: [
      "Prune and destroy heavily blighted plants off-field.",
      "Ensure rapid field drainage during heavy rains.",
      "Do not compost infected plant debris."
    ],
    sources: [
      { name: "UC IPM — Tomato Late Blight", url: "https://ipm.ucanr.edu/agriculture/tomato/late-blight/", type: "University IPM guidance" },
      { name: "ICAR — Tomato Late Blight", url: "https://epubs.icar.org.in/index.php/IndHort/article/view/164935", type: "Research publication" }
    ]
  },
  "Tomato___Bacterial_spot": {
    crop: "Tomato",
    disease: "Bacterial Spot (Xanthomonas perforans)",
    isHealthy: false,
    severityRange: { min: 20, max: 48, defaultLevel: "Moderate", defaultPct: 35 },
    solution: "Copper Oxychloride 50% WP combined with Streptocycline.",
    method: "Uniform foliar spray on damp days.",
    dosage: "2.5 g Copper Oxychloride + 0.1 g Streptocycline per litre.",
    frequency: "Every 7–10 days.",
    measures: [
      "Use certified disease-free treated seed stocks.",
      "Avoid handling plants when leaves are wet with dew.",
      "Sanitize pruning tools with 70% ethanol."
    ],
    sources: [
      { name: "UC IPM — Tomato Bacterial Spot", url: "https://ipm.ucanr.edu/agriculture/tomato/bacterial-spot/", type: "University IPM guidance" },
      { name: "TNAU — Tomato Bacterial Leaf Spot", url: "https://agritech.tnau.ac.in/crop_protection/tomato_diseases_11.html", type: "Agricultural extension" }
    ]
  },
  "Tomato___Leaf_Mold": {
    crop: "Tomato",
    disease: "Leaf Mold (Passalora fulva)",
    isHealthy: false,
    severityRange: { min: 15, max: 40, defaultLevel: "Mild", defaultPct: 22 },
    solution: "Difenoconazole 25% EC or Copper hydroxide.",
    method: "Direct spray underneath leaves where mold colonies reside.",
    dosage: "0.5 ml - 1 ml per litre of water.",
    frequency: "Every 10–14 days.",
    measures: [
      "Keep greenhouse relative humidity below 85%.",
      "Ventilate high tunnels well during dawn and dusk.",
      "Space rows sufficiently to allow ample sunlight penetration."
    ],
    sources: [
      { name: "UC IPM — Tomato Disease Management", url: "https://ipm.ucanr.edu/agriculture/tomato/", type: "General crop-management resource" },
      { name: "TNAU — Tomato Disease Resources", url: "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", type: "Agricultural extension" }
    ]
  },
  "Tomato___Septoria_leaf_spot": {
    crop: "Tomato",
    disease: "Septoria Leaf Spot (Septoria lycopersici)",
    isHealthy: false,
    severityRange: { min: 20, max: 50, defaultLevel: "Moderate", defaultPct: 38 },
    solution: "Chlorothalonil or Azoxystrobin 23% SC.",
    method: "Foliar mist covering bottom canopy upwards.",
    dosage: "1.0 ml Azoxystrobin per litre of water.",
    frequency: "Every 7–10 days.",
    measures: [
      "Mulch soil beneath plants to prevent spore splash.",
      "Strip off the lowest 30 cm of leaves once first fruits set.",
      "Rotate with non-host crops."
    ],
    sources: [
      { name: "TNAU — Septoria Leaf Spot", url: "https://agritech.tnau.ac.in/crop_protection/tomato_diseases_4.html", type: "Agricultural extension" }
    ]
  },
  "Tomato___Spider_mites Two-spotted_spider_mite": {
    crop: "Tomato",
    disease: "Two-spotted Spider Mite (Tetranychus urticae)",
    isHealthy: false,
    severityRange: { min: 10, max: 45, defaultLevel: "Mild", defaultPct: 28 },
    solution: "Neem oil 1500 ppm or Spiromesifen 22.9% SC.",
    method: "High-pressure underside spray to penetrate fine webs.",
    dosage: "1.0 ml Spiromesifen per litre or 5 ml Neem oil per litre.",
    frequency: "Twice at 5-day intervals.",
    measures: [
      "Increase ambient humidity and wash leaves with water jets.",
      "Introduce predatory mites (Phytoseiulus persimilis) in greenhouses.",
      "Eliminate weeds acting as mite reservoirs."
    ],
    sources: [
      { name: "UC IPM — Tomato Pest Management", url: "https://ipm.ucanr.edu/agriculture/tomato/", type: "General crop-management resource" },
      { name: "TNAU — Crop Protection", url: "https://agritech.tnau.ac.in/crop_protection/", type: "General crop-protection resource" }
    ]
  },
  "Tomato___Target_Spot": {
    crop: "Tomato",
    disease: "Target Spot (Corynespora cassiicola)",
    isHealthy: false,
    severityRange: { min: 25, max: 60, defaultLevel: "Moderate", defaultPct: 40 },
    solution: "Boscalid + Pyraclostrobin or Mancozeb.",
    method: "Foliar spray with fine droplets.",
    dosage: "1.5 g per litre of water.",
    frequency: "Every 10 days.",
    measures: [
      "Avoid excessive nitrogen fertilization promoting dense vegetative canopies.",
      "Stake and tie plants promptly."
    ],
    sources: [
      { name: "CABI — Crop Health and Protection Resources", url: "https://www.cabidigitallibrary.org/", type: "General crop-protection resource" },
      { name: "TNAU — Tomato Disease Resources", url: "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", type: "Agricultural extension" }
    ]
  },
  "Tomato___Tomato_mosaic_virus": {
    crop: "Tomato",
    disease: "Tomato Mosaic Virus (ToMV)",
    isHealthy: false,
    severityRange: { min: 30, max: 70, defaultLevel: "Moderate", defaultPct: 48 },
    solution: "No curative chemical. Apply micronutrient foliar spray & systemic elicitor.",
    method: "Spray zinc/boron micronutrient blends to sustain vigor.",
    dosage: "1.5 g multi-micronutrient mixture per litre.",
    frequency: "Once every 15 days.",
    measures: [
      "Rogue out and incinerate infected plants immediately.",
      "Prohibit tobacco use near crops (mechanical transmission vector).",
      "Wash hands and shears with 20% non-fat dry milk solution before working."
    ],
    sources: [
      { name: "UC IPM — Tomato Virus Symptoms and Identification", url: "https://ipm.ucanr.edu/agriculture/tomato/diseases-virus-symptoms-you-may-see/", type: "University IPM guidance" }
    ]
  },
  "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
    crop: "Tomato",
    disease: "Tomato Yellow Leaf Curl Virus (TYLCV)",
    isHealthy: false,
    severityRange: { min: 35, max: 75, defaultLevel: "Severe", defaultPct: 54 },
    solution: "Control whitefly vector with Imidacloprid 17.8% SL or Thiamethoxam.",
    method: "Systemic spray at early dawn when whiteflies are sluggish.",
    dosage: "0.5 ml Imidacloprid per litre of water.",
    frequency: "Every 10–12 days if vector persists.",
    measures: [
      "Install yellow sticky traps (15–20 traps per acre).",
      "Erect fine insect-proof nylon netting (50 mesh) in nurseries.",
      "Remove alternative weed hosts surrounding field boundaries."
    ],
    sources: [
      { name: "UC IPM — Tomato Yellow Leaf Curl", url: "https://ipm.ucanr.edu/agriculture/tomato/tomato-yellow-leaf-curl/", type: "University IPM guidance" },
      { name: "TNAU — Tomato Leaf Curl", url: "https://agritech.tnau.ac.in/crop_protection/tomato_diseases_6.html", type: "Agricultural extension" }
    ]
  },

  // Potato (3 classes)
  "Potato___healthy": {
    crop: "Potato",
    disease: "Healthy",
    isHealthy: true,
    severityRange: { min: 0, max: 0, defaultLevel: "Healthy", defaultPct: 0 },
    solution: "No chemical fungicide necessary.",
    method: "Consistent soil hilling and ridge protection.",
    dosage: "Organic compost & biofertilizers.",
    frequency: "Weekly field scouting.",
    measures: [
      "Keep tuber ridges well covered to protect tubers from light greening.",
      "Maintain uniform soil moisture during tuber bulking phase."
    ],
    sources: [
      { name: "UC IPM — Potato Pest Management Guidelines", url: "https://ipm.ucanr.edu/agriculture/potato/", type: "University IPM guidance" },
      { name: "TNAU — Potato Crop Management", url: "https://agritech.tnau.ac.in/horticulture/horti_vegetables_potato.html", type: "Agricultural extension" }
    ]
  },
  "Potato___Early_blight": {
    crop: "Potato",
    disease: "Early Blight (Alternaria solani)",
    isHealthy: false,
    severityRange: { min: 20, max: 50, defaultLevel: "Moderate", defaultPct: 36 },
    solution: "Mancozeb 75% WP or Propineb 70% WP.",
    method: "Foliar spray over potato canopy.",
    dosage: "2.0 g per litre of water.",
    frequency: "Every 8–10 days.",
    measures: [
      "Avoid nutrient stress (especially potassium and nitrogen deficiency).",
      "Kill vines 10-14 days before harvest to solidify tuber skins."
    ],
    sources: [
      { name: "TNAU — Potato Early Blight", url: "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_potato_2.html", type: "Agricultural extension" }
    ]
  },
  "Potato___Late_blight": {
    crop: "Potato",
    disease: "Late Blight (Phytophthora infestans)",
    isHealthy: false,
    severityRange: { min: 40, max: 85, defaultLevel: "Severe", defaultPct: 68 },
    solution: "Cymoxanil + Mancozeb (Curzate M8) or Dimethomorph 50% WP.",
    method: "Complete protective canopy wash.",
    dosage: "2.5 g Cymoxanil+Mancozeb per litre.",
    frequency: "Every 5–7 days in cloud/mist weather.",
    measures: [
      "Check weather warnings via potato blight decision support tools.",
      "Destroy volunteer potato tubers from preceding seasons.",
      "Ensure proper tuber earthing up to prevent zoospore tuber wash-in."
    ],
    sources: [
      { name: "TNAU — Potato Late Blight", url: "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_potato_1.html", type: "Agricultural extension" },
      { name: "ICAR — Potato Late Blight and Its Management", url: "https://epubs.icar.org.in/index.php/IndHort/article/view/102049", type: "Research publication" }
    ]
  },

  // Bell Pepper (2 classes)
  "Pepper,_bell___healthy": {
    crop: "Bell Pepper",
    disease: "Healthy",
    isHealthy: true,
    severityRange: { min: 0, max: 0, defaultLevel: "Healthy", defaultPct: 0 },
    solution: "No treatment required.",
    method: "Good soil aeration, staking, and drip fertigation.",
    dosage: "Calcium nitrate to prevent blossom end rot.",
    frequency: "Regular weekly inspection.",
    measures: [
      "Maintain consistent soil moisture levels.",
      "Ensure proper trellis support to bear bell pepper fruit weight."
    ],
    sources: [
      { name: "UC IPM — Pepper Crop Management", url: "https://ipm.ucanr.edu/agriculture/peppers/", type: "General crop-management resource" },
      { name: "ICAR — Indian Institute of Horticultural Research", url: "https://iihr.res.in/", type: "General institutional resource" }
    ]
  },
  "Pepper,_bell___Bacterial_spot": {
    crop: "Bell Pepper",
    disease: "Bacterial Spot (Xanthomonas euvesicatoria)",
    isHealthy: false,
    severityRange: { min: 15, max: 45, defaultLevel: "Moderate", defaultPct: 31 },
    solution: "Copper Hydroxide combined with Mancozeb.",
    method: "Spray under cool, dry conditions with thorough plant coverage.",
    dosage: "2.0 g Copper Hydroxide + 1.5 g Mancozeb per litre.",
    frequency: "Every 7–10 days.",
    measures: [
      "Use certified hot water-treated seed lines.",
      "Avoid sprinkler irrigation; use subterranean or surface drip lines.",
      "Sterilize pruning stakes and ties before reuse."
    ],
    sources: [
      { name: "UC IPM — Bacterial Spot of Peppers", url: "https://ipm.ucanr.edu/agriculture/peppers/bacterial-spot/", type: "University IPM guidance" },
      { name: "TNAU — Bacterial Leaf Spot of Chilli and Pepper", url: "https://agritech.tnau.ac.in/crop_protection/chilli_diseases_4.html", type: "Agricultural extension" }
    ]
  }
};

export const CROP_METADATA = [
  {
    crop: "Tomato",
    classesCount: "10 classes",
    icon: "🍅",
    color: "#FF9D9D",
    desc: "Bacterial Spot, Early Blight, Late Blight, Leaf Mold, Septoria, Spider Mites, Target Spot, Mosaic Virus, Yellow Curl Virus, Healthy."
  },
  {
    crop: "Potato",
    classesCount: "3 classes",
    icon: "🥔",
    color: "#FFC5AA",
    desc: "Early Blight, Late Blight, Healthy."
  },
  {
    crop: "Bell Pepper",
    classesCount: "2 classes",
    icon: "🫑",
    color: "#BBF1D2",
    desc: "Bacterial Spot, Healthy."
  }
];

export const INITIAL_HISTORY = [
  {
    id: "hist-1",
    crop: "Tomato",
    disease: "Early Blight",
    severity: "Moderate (24.5%)",
    severityLevel: "Moderate",
    severityPct: 24.5,
    date: "12 Nov 2024 (Demonstration)",
    confidence: "99.3%",
    classKey: "Tomato___Early_blight",
    thumb: "/sample_images/tomato_early_blight_leaf.jpg",
    gradcam: "/sample_images/tomato_gradcam.jpg",
    isDemo: true,
    fullData: {
      crop: "Tomato",
      disease: "Early Blight (Alternaria solani)",
      scientific_name: "Alternaria solani",
      confidence: "99.3%",
      severityLevel: "Moderate",
      severityPct: 24.5,
      severityDescription: "Moderate foliar infection covering approximately 24.5% of total leaf area (10%–30% threshold).",
      previewUrl: "/sample_images/tomato_early_blight_leaf.jpg",
      gradcamUrl: "/sample_images/tomato_gradcam.jpg",
      solution: "Broad-spectrum protectant: Mancozeb 75% WP or Chlorothalonil 75% WP.",
      method: "Thorough coverage of upper and lower leaf surfaces.",
      dosage: "2.5 g per litre of clean water.",
      frequency: "Once every 7–10 days during warm, humid conditions.",
      measures: [
        "Remove and incinerate infected foliage off-field.",
        "Improve trellis spacing to 60 cm for cross-ventilation.",
        "Avoid overhead sprinkler irrigation."
      ],
      sources: [
        { name: "TNAU — Tomato Disease Resources", url: "https://agritech.tnau.ac.in/crop_protection/crop_prot_crop%20diseases_veg_tomato.html", type: "Agricultural extension" },
        { name: "ICAR — Managing Tomato Early Blight", url: "https://epubs.icar.org.in/index.php/IndHort/article/view/84679", type: "Research publication" }
      ],
      disclaimer: "STATUTORY PESTICIDE SAFETY DISCLAIMER: Fungicides must be applied in strict adherence to approved label guidelines and local safety protocols."
    }
  },
  {
    id: "hist-2",
    crop: "Potato",
    disease: "Healthy",
    severity: "Healthy (0.0%)",
    severityLevel: "Healthy",
    severityPct: 0.0,
    date: "10 Nov 2024 (Demonstration)",
    confidence: "100.0%",
    classKey: "Potato___healthy",
    thumb: "/sample_images/sample_leaf.jpg",
    gradcam: "/sample_images/sample_gradcam.jpg",
    isDemo: true,
    fullData: {
      crop: "Potato",
      disease: "Healthy",
      scientific_name: "Solanum tuberosum",
      confidence: "100.0%",
      severityLevel: "Healthy",
      severityPct: 0.0,
      severityDescription: "Foliage exhibits uniform green pigmentation with 0.0% necrotic or chlorotic lesion area (Healthy specimen).",
      previewUrl: "/sample_images/sample_leaf.jpg",
      gradcamUrl: "/sample_images/sample_gradcam.jpg",
      solution: "No chemical fungicide necessary.",
      method: "Consistent soil hilling and ridge protection.",
      dosage: "Organic compost & biofertilizers.",
      frequency: "Weekly field scouting.",
      measures: [
        "Keep tuber ridges well covered to protect tubers from light greening.",
        "Maintain uniform soil moisture during tuber bulking phase."
      ],
      sources: [
        { name: "UC IPM — Potato Pest Management Guidelines", url: "https://ipm.ucanr.edu/agriculture/potato/", type: "University IPM guidance" },
        { name: "TNAU — Potato Crop Management", url: "https://agritech.tnau.ac.in/horticulture/horti_vegetables_potato.html", type: "Agricultural extension" }
      ],
      disclaimer: "STATUTORY PESTICIDE SAFETY DISCLAIMER: No chemical pesticide required for healthy plants."
    }
  }
];
