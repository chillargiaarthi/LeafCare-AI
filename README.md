# 🌿 LeafCare AI

**[🌐 Live Application](YOUR_DEPLOYED_APPLICATION_URL) · [💻 GitHub Repository](YOUR_GITHUB_REPOSITORY_URL)**

LeafCare AI is a deep learning-based web application that analyzes plant leaf images to identify potential diseases, estimate disease severity, explain predictions using Grad-CAM, and provide agricultural treatment recommendations.

## ✨ Key Features

- **Disease Detection:** Identifies 15 disease and healthy classes across Tomato, Potato, and Bell Pepper.
- **Grad-CAM Explainability:** Visualizes important regions influencing the AI prediction.
- **Severity Estimation:** Estimates affected leaf area and categorizes severity as Mild, Moderate, or Severe.
- **Treatment Recommendations:** Provides disease-specific agricultural guidance using a curated knowledge base.
- **Safety Checks:** Detects uncertain predictions and withholds chemical treatment details when necessary.
- **PDF Reports:** Generates downloadable plant disease analysis reports.

## ⚙️ How It Works

```text
Leaf Image Upload
       ↓
Image Preprocessing
       ↓
EfficientNet-B0 Classification
       ↓
Disease Identification
       ↓
Grad-CAM Visualization
       ↓
Severity Estimation
       ↓
IPM-Based Treatment Recommendations
       ↓
Analysis Dashboard & PDF Report
```

## 🌱 Supported Crops

- 🍅 **Tomato:** 10 classes
- 🥔 **Potato:** 3 classes
- 🫑 **Bell Pepper:** 2 classes

**Total: 15 disease and healthy classes.**

## 📊 Model Performance

**Model:** EfficientNet-B0

Evaluated on an untouched test dataset of 3,416 images.

- **Accuracy:** 94.29%
- **Macro Precision:** 89.93%
- **Macro Recall:** 95.00%
- **Macro F1-Score:** 91.63%

**Dataset:** 22,773 unique PlantVillage images after exact duplicate removal.

## 🛠️ Technology Stack

- **Frontend:** React, Vite, JavaScript
- **Backend:** Python, FastAPI
- **Deep Learning:** PyTorch, EfficientNet-B0
- **Explainable AI:** Grad-CAM
- **Image Processing:** OpenCV, Pillow, NumPy
- **PDF Generation:** ReportLab

## 🔬 Project Highlights

- Unified 15-class EfficientNet-B0 model.
- SHA-256-based dataset deduplication.
- Stratified 70:15:15 dataset split.
- Temperature-scaled confidence estimation.
- Prediction uncertainty safeguards.
- Evidence-based agricultural knowledge base.
- Downloadable PDF analysis reports.

## ⚠️ Disclaimer

LeafCare AI is an educational plant disease screening and decision-support system. Its predictions and recommendations should be verified with qualified agricultural experts. Always follow locally approved pesticide labels and safety guidelines.

