"""
Project structure documentation
"""

# HEART DETECTION MACHINE LEARNING PROJECT
# ==========================================

PROJECT_STRUCTURE = """
Heart_Detection_System/
│
├── data/                          # Data directory
│   ├── raw/
│   │   └── heart.csv             # Raw heart disease dataset
│   ├── processed/
│   │   └── cleaned_heart.csv     # Preprocessed data
│   └── external/                 # External data sources
│
├── notebooks/                     # Jupyter notebooks
│   ├── 01_data_analysis.ipynb    # EDA and data exploration
│   ├── 02_model_experiments.ipynb # Model training and comparison
│   └── visualization.ipynb        # Results visualization
│
├── src/                           # Source code modules
│   ├── __init__.py
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   └── config.py             # Configuration and settings
│   │
│   ├── data/                      # Data processing
│   │   ├── __init__.py
│   │   ├── load_data.py          # Data loading
│   │   ├── preprocessing.py      # Data cleaning and preprocessing
│   │   └── feature_engineering.py # Feature creation
│   │
│   ├── models/                    # Machine learning models
│   │   ├── __init__.py
│   │   ├── train.py              # Model training
│   │   ├── evaluate.py           # Model evaluation
│   │   └── predict.py            # Predictions
│   │
│   ├── visualization/
│   │   ├── __init__.py
│   │   └── plots.py              # Plotting and visualization
│   │
│   └── utils/                     # Utility functions
│       ├── __init__.py
│       ├── helper_functions.py   # Helper functions
│       └── logger.py             # Logging setup
│
├── models/                        # Trained models
│   ├── trained_model.pkl         # Serialized trained model
│   └── scaler.pkl                # Feature scaler
│
├── app/                           # Streamlit web application
│   ├── app.py                    # Main Streamlit app
│   ├── components/               # Reusable components
│   │   ├── input_form.py
│   │   └── result_display.py
│   └── assets/                   # Static assets
│       ├── style.css
│       └── logo.png
│
├── api/                           # Flask REST API
│   └── api.py                    # API endpoints
│
├── tests/                         # Unit tests
│   ├── __init__.py
│   ├── test_model.py             # Model tests
│   └── test_preprocessing.py     # Preprocessing tests
│
├── deployment/                    # Deployment files
│   ├── Dockerfile                # Docker container config
│   ├── docker-compose.yml        # Docker compose setup
│   └── deployment_guide.md       # Deployment instructions
│
├── logs/                          # Application logs
│   └── app.log
│
├── main.py                        # Main entry point
├── api_client.py                  # API client example
├── requirements.txt               # Python dependencies
├── .gitignore                     # Git ignore rules
├── .env.example                   # Environment template
├── README.md                      # Project documentation
├── QUICKSTART.md                  # Quick start guide
└── STRUCTURE.md                   # This file

TOTAL FILES: 50+
"""

KEY_COMPONENTS = {
    'Data Processing': [
        'src/data/load_data.py - DataLoader class',
        'src/data/preprocessing.py - DataPreprocessor class',
        'src/data/feature_engineering.py - FeatureEngineer class'
    ],
    'Model Training': [
        'src/models/train.py - ModelTrainer class',
        'src/models/evaluate.py - ModelEvaluator class',
        'src/models/predict.py - ModelPredictor class'
    ],
    'Web Interface': [
        'app/app.py - Streamlit web application',
        'app/components/ - Reusable UI components'
    ],
    'API': [
        'api/api.py - Flask REST API',
        'api_client.py - Python API client'
    ],
    'Configuration': [
        'src/config/config.py - Settings management',
        '.env.example - Environment variables',
        'requirements.txt - Dependencies'
    ],
    'Testing': [
        'tests/test_model.py - Model tests',
        'tests/test_preprocessing.py - Preprocessing tests'
    ]
}

DATA_FLOW = """
1. DATA LOADING
   └─ raw/heart.csv → DataLoader.load_csv()
   
2. PREPROCESSING
   └─ DataPreprocessor.preprocess()
      ├─ Handle missing values
      ├─ Remove duplicates
      ├─ Remove outliers
      └─ Scale features
   
3. FEATURE ENGINEERING
   └─ FeatureEngineer.create_*()
      ├─ Polynomial features
      ├─ Interaction features
      └─ Ratio features
   
4. TRAIN/TEST SPLIT
   └─ train_test_split(80/20)
   
5. MODEL TRAINING
   └─ ModelTrainer.train()
      ├─ Random Forest
      ├─ XGBoost
      ├─ SVM
      ├─ Neural Network
      └─ Logistic Regression
   
6. EVALUATION
   └─ ModelEvaluator.evaluate()
      ├─ Accuracy, Precision, Recall, F1
      ├─ ROC AUC
      └─ Confusion Matrix
   
7. PREDICTION
   └─ ModelPredictor.predict()
      ├─ Single prediction
      ├─ Batch prediction
      └─ Explain prediction
   
8. DEPLOYMENT
   ├─ Web App: streamlit run app/app.py
   ├─ API: python api/api.py
   └─ Docker: docker run heart-detection
"""

FILE_DESCRIPTIONS = {
    'main.py': 'Entry point with CLI for all operations',
    'app/app.py': 'Streamlit web interface for predictions',
    'api/api.py': 'Flask REST API server',
    'src/config/config.py': 'Configuration parameters and settings',
    'src/data/load_data.py': 'Dataset loading and preprocessing',
    'src/models/train.py': 'Model training and utilities',
    'src/models/evaluate.py': 'Model evaluation metrics',
    'src/models/predict.py': 'Making predictions on new data',
    'notebooks/01_data_analysis.ipynb': 'Exploratory data analysis',
    'notebooks/02_model_experiments.ipynb': 'Model experimentation',
    'notebooks/visualization.ipynb': 'Results visualization',
    'api_client.py': 'Python client for API',
    'deployment/Dockerfile': 'Docker container configuration',
}

print(__doc__)
