# ⚡ LowData ML Studio — NeuralFew

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Flask-v2.3%2B-darkgreen?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/TensorFlow-2.13%2B-orange?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow 2.13+">
  <img src="https://img.shields.io/badge/License-MIT-blueviolet?style=for-the-badge" alt="MIT License">
</div>

---

**LowData ML Studio (NeuralFew)** is a premium full-stack Machine Learning dashboard designed to solve the challenges of **low-data learning** for image classification. Through transfer learning, visual analysis, image preprocessing, and data augmentation, it empowers users to build high-performance image classification models with minimal training data.

---

## ✨ Features

- **🔒 Secure Authentication & Multi-User Isolation**: Every registered user gets an isolated environment with their own datasets, trained models, prediction history, and output folders.
- **📦 Dataset Upload & Auto-Validation**: Accepts standard ZIP archives organized by class subfolders. Automatically detects structural errors, filters out non-image files, fixes folder hierarchies, and flags class imbalances.
- **📊 Step 1: Interactive Data Analysis**: Explore class distributions and class balances through responsive Doughnut/Bar charts (powered by Chart.js) and preview dataset images.
- **⚙️ Step 2: Image Preprocessing**: Custom pipelines to resize, normalize, and verify consistency across all uploaded images.
- **🔄 Step 3: Advanced Data Augmentation**: Multiplies your small dataset (default 3x) using random rotations, shifts, shears, zooms, and horizontal flips to counter overfitting.
- **🔍 Step 4: Post-Processing & Verification**: Double-check the quality of augmented datasets before sending them to the training pipeline.
- **🏗️ Step 5: Transfer Learning Model Builder**: Build state-of-the-art neural networks using **MobileNetV2** or **ResNet50** backbones pre-trained on ImageNet, custom dropout layers, and dense classifier heads.
- **🚀 Step 6: Live Training Pipeline**: Train models directly in the web app with real-time loss/accuracy plots, learning rate adaptation, and early-stopping checkpoints.
- **📈 Step 7: Multi-Dimensional Evaluation**: Analyze macro precision, recall, F1-scores, class-specific metrics, and an interactive heatmap-based **Confusion Matrix**.
- **🔮 Step 8: Multi-Model Inference & Predictor**: Upload new images and run inference on any of your custom-trained models.
- **📜 Prediction History & Model Library**: Keep track of previous inference results in a searchable history log and manage your saved models (`.h5` files).

---

## 🛠️ ML Pipeline Flow

```mermaid
graph TD
    A[Upload ZIP Dataset] --> B[Auto-Fix & Validation]
    B --> C[Interactive Data Analysis]
    C --> D[Image Preprocessing]
    D --> E[Data Augmentation & Multiplication]
    E --> F[Select MobileNetV2 / ResNet50]
    F --> G[Run Interactive Training]
    G --> H[Check Confusion Matrix & F1-Scores]
    H --> I[Inference on New Images]
```

---

## 📁 Project Architecture

The repository is structured logically to separate ML operations, backend routing, and dynamic frontend templates:

```
LowDataMLStudio/
├── app.py                  # Flask Application (Auth, API Endpoints, Session Management)
├── requirements.txt        # Python Dependencies
├── users.csv               # User authentication database
├── ml/                     # Machine Learning Core Logic
│   ├── __init__.py
│   ├── data_analysis.py    # Class counts, avg size, and image sampling
│   ├── preprocessing.py    # Resize, normalize, and input standardizations
│   ├── augmentation.py     # Image multiplication & transformations
│   ├── post_processing.py  # Validation of augmented datasets
│   ├── model_building.py   # MobileNetV2 and ResNet50 transfer learning configurations
│   ├── training.py         # Model compilation, optimization, and training loops
│   ├── evaluation.py       # Metrics calculations and Confusion Matrix generator
│   └── prediction.py       # Multi-model inference handler
├── static/                 # Static Assets
│   ├── shared.css          # Modern unified dark-mode stylesheet & design system
│   └── shared-bg.js        # Ambient micro-particle canvas background script
├── templates/              # Flask HTML Templates
│   ├── landing.html        # Interactive marketing homepage
│   ├── signin.html         # User sign-in screen
│   ├── signup.html         # Registration page
│   ├── dashboard.html      # Central statistics hub
│   ├── datasets.html       # Dataset uploads and management
│   ├── data_analysis.html  # Step 1: Dataset visual analysis
│   ├── preprocessing.html  # Step 2: Image preprocessing parameters
│   ├── augmentation.html   # Step 3: Image data augmentation
│   ├── post_processing.html# Step 4: Post-processing verification
│   ├── model_building.html # Step 5: Transfer learning model setup
│   ├── training.html       # Step 6: Visual training loop
│   ├── evaluation.html     # Step 7: Confusion Matrix & F1 evaluation
│   ├── prediction.html     # Step 8: Image prediction & testing
│   ├── models.html         # User's model manager library
│   └── history.html        # User's inference prediction log
├── uploads/                # Directory for user uploaded ZIPs (Temporary)
├── outputs/                # Directory for processed datasets (Temporary)
└── user_data/              # Isolated directory containing user-specific files (Auto-generated)
```

---

## 🔗 Route Map & Navigation

| URL / Endpoints | Page Description | Access Control |
| :--- | :--- | :--- |
| `/home` or `/` | Landing marketing page | Public |
| `/signin` | Login authentication page | Public |
| `/signup` | User account registration | Public |
| `/dashboard` | Central dashboard / Quick Stats | Registered Users |
| `/datasets.html` | Manage, validate, and upload datasets | Registered Users |
| `/data_analysis.html` | Step 1: Explanatory class data graphs | Registered Users |
| `/preprocessing.html` | Step 2: Image resizing & standardization | Registered Users |
| `/augmentation.html` | Step 3: Augment data (3x replication) | Registered Users |
| `/post_processing.html`| Step 4: Quality verification check | Registered Users |
| `/model_building.html` | Step 5: Transfer learning hyperparameter setup | Registered Users |
| `/training.html` | Step 6: Real-time visual model training | Registered Users |
| `/evaluation.html` | Step 7: Metric gauges, Radar Chart, CM | Registered Users |
| `/prediction.html` | Step 8: Multi-model live prediction testing | Registered Users |
| `/models.html` | List, download, or delete trained `.h5` files | Registered Users |
| `/history.html` | View previous prediction outputs | Registered Users |

---

## 🚀 Quick Start & Installation

Ensure you have **Python 3.10+** installed on your system.

### 1. Clone the Repository
```bash
git clone https://github.com/HariGodGamer/LowDataMLStudio.git
cd LowDataMLStudio
```

### 2. Install Required Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
python app.py
```

The application will start, printing the local address to your terminal:
```
Starting ML Studio on http://localhost:5000
```
- Open **`http://localhost:5000/`** to register/log in and begin building models.
- Access the homepage directly at **`http://localhost:5000/home`**.

---

## 📱 Responsiveness & Design System

- Built with a modern, glassmorphic dark UI.
- Incorporates ambient canvas micro-particle physics backgrounds on all pages.
- Includes full mobile support with an animated navigation drawer and hamburger menu (☰) on viewport widths `≤ 768px`.
- Offers quick accessibility with a persistent **Home** button located at the bottom-right of the interface.
