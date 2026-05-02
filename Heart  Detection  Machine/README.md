# HDDM - Heart Disease Detection Machine

## 🚀 Live Demo
**Try HDDM Now:** https://hddm-detection.streamlit.app

**Website Name:** HDDM  
**Created by:** Sneha  
**Purpose:** Advanced AI-Powered Cardiac Health Analysis

## Overview
HDDM is a professional machine learning system for predicting heart disease risk based on patient health metrics. This project includes data preprocessing, advanced ensemble model training, beautiful web interface, and REST API.

## ✨ Features
- **AI-Powered Risk Assessment**: Ensemble machine learning (Random Forest + Gradient Boosting + XGBoost)
- **Personalized Health Recommendations**: Diet plans tailored to your risk level
- **Health Metrics Tracking**: Monitor your cardiovascular health over time
- **Symptom Checker**: Identify critical symptoms requiring immediate attention
- **Doctor Reports**: Generate shareable reports for your healthcare provider
- **Beautiful Web Interface**: Professional Streamlit app with pink/white theme
- **REST API**: Flask API for integration with other applications
- **Comprehensive Documentation**: Full deployment and usage guides

## Project Structure
```
HDDM/
├── data/                  # Data directory
│   ├── raw/              # Raw cardiac data
│   ├── processed/        # Processed datasets
│   └── external/         # External resources
├── notebooks/            # Jupyter notebooks
├── src/                  # Source code
│   ├── config/          # Configuration
│   ├── data/            # Data loading & preprocessing
│   ├── models/          # Ensemble model training
│   ├── utils/           # Utilities
│   └── visualization/   # Plotting
├── app/                 # Streamlit web app
│   ├── app.py          # Main application
│   └── components/     # UI components
├── api/                 # Flask REST API
├── deployment/          # Docker & deployment
├── tests/               # Unit tests
├── .streamlit/          # Streamlit config
├── requirements.txt     # Dependencies
└── README.md           # This file
```

## 🚀 Quick Start

### Local Installation
1. Clone repository:
```bash
git clone <repository_url>
cd HDDM
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Setup Project
```bash
python main.py --setup
```

### Train Model
```bash
python main.py --train
```

### Make Predictions
```bash
python main.py --predict
```

### Run Web App
```bash
python main.py --app
# or
streamlit run app/app.py
```

### Run REST API
```bash
python main.py --api
# or
python api/api.py
```

### Run All Steps
```bash
python main.py --all
```

## API Endpoints

### 1. Health Check
```bash
GET /health
```
Response:
```json
{
  "status": "healthy",
  "message": "Heart Disease Detection API is running"
}
```

### 2. Single Prediction
```bash
POST /predict
Content-Type: application/json

{
  "age": 50,
  "sex": 1,
  "cp": 0,
  "trestbps": 120,
  "chol": 240,
  "fbs": 0,
  "restecg": 0,
  "thalach": 150,
  "exang": 0,
  "oldpeak": 1.5,
  "slope": 1,
  "ca": 0,
  "thal": 2
}
```

### 3. Batch Prediction
```bash
POST /predict-batch
Content-Type: application/json

{
  "samples": [
    {"age": 50, "sex": 1, ...},
    {"age": 45, "sex": 0, ...}
  ]
}
```

### 4. Explain Prediction
```bash
POST /explain
Content-Type: application/json

{
  "age": 50,
  "sex": 1,
  ...
}
```

## Running Tests
```bash
python -m pytest tests/
# or
python -m unittest discover tests/
```

## Model Performance
- **Accuracy**: ~85%
- **Precision**: ~0.82
- **Recall**: ~0.88
- **ROC AUC**: ~0.90

## Features Used
- Age
- Sex
- Chest Pain Type
- Resting Blood Pressure
- Serum Cholesterol
- Fasting Blood Sugar
- Resting ECG
- Max Heart Rate Achieved
- Exercise Induced Angina
- ST Depression
- Slope of ST Segment
- Number of Major Vessels
- Thalassemia Type

## Technologies Used
- **Machine Learning**: scikit-learn, XGBoost
- **Data Processing**: pandas, numpy
- **Web Framework**: Streamlit, Flask
- **Visualization**: matplotlib, seaborn, plotly
- **Testing**: unittest
- **Containerization**: Docker

## Configuration
Edit `src/config/config.py` to modify:
- Model type and parameters
- Data paths
- API settings
- Logging configuration

## Deployment

### Docker
Build and run using Docker:
```bash
docker build -t heart-detection .
docker run -p 5000:5000 heart-detection
```

See `deployment/deployment_guide.md` for more details.

## Disclaimer
This application is for educational purposes only and should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult with a qualified healthcare professional.

## License
MIT License

## Contributing
Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## Author
Vaibhav Dhole

## Contact
For questions or suggestions, please contact [your-email@example.com]

## Acknowledgments
- Heart Disease dataset from UCI Machine Learning Repository
- Inspiration from healthcare ML projects
- The open-source community
