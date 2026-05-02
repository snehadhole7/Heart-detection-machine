"""
Configuration module for Heart Detection System
"""
import os
from pathlib import Path

class Config:
    """Base configuration class"""
    
    # Project paths
    PROJECT_ROOT = Path(__file__).parent.parent.parent
    DATA_DIR = PROJECT_ROOT / "data"
    RAW_DATA_DIR = DATA_DIR / "raw"
    PROCESSED_DATA_DIR = DATA_DIR / "processed"
    EXTERNAL_DATA_DIR = DATA_DIR / "external"
    
    MODELS_DIR = PROJECT_ROOT / "models"
    LOGS_DIR = PROJECT_ROOT / "logs"
    NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"
    
    # Data files
    RAW_DATA_FILE = RAW_DATA_DIR / "heart.csv"
    PROCESSED_DATA_FILE = PROCESSED_DATA_DIR / "cleaned_heart.csv"
    
    # Model files
    TRAINED_MODEL_PATH = MODELS_DIR / "trained_model.pkl"
    SCALER_PATH = MODELS_DIR / "scaler.pkl"
    
    # Model parameters
    MODEL_TYPE = "random_forest"  # Options: random_forest, xgboost, svm, neural_network, gradient_boosting, ensemble
    RANDOM_STATE = 42
    TEST_SIZE = 0.2
    VALIDATION_SIZE = 0.1
    
    # Feature parameters
    FEATURES = [
        'age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg',
        'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal'
    ]
    TARGET = 'target'
    
    # Preprocessing parameters
    SCALING_METHOD = 'standard'  # Options: standard, minmax
    HANDLE_MISSING = 'mean'  # Options: mean, median, drop
    
    # API parameters
    API_HOST = "0.0.0.0"
    API_PORT = 5000
    API_DEBUG = True
    
    # Logging
    LOG_LEVEL = "INFO"
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    LOG_FILE = LOGS_DIR / "app.log"
    
    # App parameters
    APP_TITLE = "Heart Disease Detection System"
    APP_DESCRIPTION = "Predict the risk of heart disease based on patient health metrics"
    
    @classmethod
    def create_directories(cls):
        """Create necessary directories if they don't exist"""
        for directory in [cls.RAW_DATA_DIR, cls.PROCESSED_DATA_DIR, 
                         cls.EXTERNAL_DATA_DIR, cls.MODELS_DIR, cls.LOGS_DIR]:
            directory.mkdir(parents=True, exist_ok=True)


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    LOG_LEVEL = "WARNING"


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    TEST_SIZE = 0.3


# Get configuration based on environment
def get_config():
    """Get configuration based on ENVIRONMENT variable"""
    env = os.getenv('ENVIRONMENT', 'development')
    if env == 'production':
        return ProductionConfig
    elif env == 'testing':
        return TestingConfig
    else:
        return DevelopmentConfig


CONFIG = get_config()
