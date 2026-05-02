"""
Main entry point for Heart Detection System
"""
import argparse
import os
from pathlib import Path

# Add project root to path
import sys
sys.path.insert(0, str(Path(__file__).parent))

from src.config.config import CONFIG, get_config
from src.data.load_data import DataLoader, generate_sample_data
from src.data.preprocessing import DataPreprocessor
from src.data.feature_engineering import FeatureEngineer
from src.models.train import ModelTrainer
from src.models.evaluate import ModelEvaluator
from src.models.predict import ModelPredictor
from src.utils.logger import setup_logger
from src.utils.helper_functions import save_pickle

logger = setup_logger(__name__)

def setup():
    """Setup project directories and generate sample data"""
    logger.info("Setting up project...")
    CONFIG.create_directories()
    
    # Generate sample data if it doesn't exist
    if not CONFIG.RAW_DATA_FILE.exists():
        logger.info("Generating sample data...")
        generate_sample_data()
    
    logger.info("Setup completed")

def preprocess_data():
    """Load and preprocess data"""
    logger.info("Loading and preprocessing data...")
    
    # Load data
    loader = DataLoader(CONFIG.RAW_DATA_FILE)
    data = loader.load_csv()
    
    if data is None:
        logger.error("Failed to load data")
        return None, None
    
    # Split features and target
    X, y = loader.split_features_target()
    
    # Preprocess
    preprocessor = DataPreprocessor()
    X_processed, y = preprocessor.preprocess(X, y)
    
    # Save processed data
    processed_df = X.copy()
    processed_df['target'] = y
    processed_df.to_csv(CONFIG.PROCESSED_DATA_FILE, index=False)
    logger.info(f"Processed data saved to {CONFIG.PROCESSED_DATA_FILE}")
    
    # Save scaler
    save_pickle(preprocessor.scaler, CONFIG.SCALER_PATH)
    
    return X_processed, y

def train_model(X, y):
    """Train model"""
    logger.info(f"Training {CONFIG.MODEL_TYPE} model...")
    
    trainer = ModelTrainer(CONFIG.MODEL_TYPE)
    trainer.create_model()
    trainer.split_data(X, y)
    
    # Train
    model = trainer.train()
    
    # Evaluate
    y_pred = model.predict(trainer.X_test)
    y_pred_proba = model.predict_proba(trainer.X_test)
    
    evaluator = ModelEvaluator(model)
    metrics = evaluator.evaluate(trainer.X_test, trainer.y_test)
    
    evaluator.print_metrics()
    
    # Save model
    trainer.save_model()
    logger.info(f"Model saved to {CONFIG.TRAINED_MODEL_PATH}")
    
    return model, metrics

def make_predictions(model_predictor, sample_data):
    """Make predictions"""
    logger.info("Making predictions...")
    
    # Single prediction
    result = model_predictor.predict_single(sample_data)
    logger.info(f"Prediction result: {result}")
    
    return result

def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description="Heart Detection System",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --setup
  python main.py --train
  python main.py --predict
  python main.py --app
  python main.py --api
        """
    )
    
    parser.add_argument('--setup', action='store_true', 
                       help='Setup project and generate sample data')
    parser.add_argument('--train', action='store_true', 
                       help='Train model')
    parser.add_argument('--predict', action='store_true', 
                       help='Make predictions on sample data')
    parser.add_argument('--app', action='store_true', 
                       help='Run Streamlit app')
    parser.add_argument('--api', action='store_true', 
                       help='Run Flask API')
    parser.add_argument('--all', action='store_true', 
                       help='Run all steps (setup, train, predict)')
    
    args = parser.parse_args()
    
    try:
        CONFIG.create_directories()
        
        if args.setup or args.all:
            setup()
        
        if args.train or args.all:
            X, y = preprocess_data()
            if X is not None:
                model, metrics = train_model(X, y)
        
        if args.predict or args.all:
            # Load model
            predictor = ModelPredictor()
            
            # Sample prediction
            sample = {
                'age': 50,
                'sex': 1,
                'cp': 0,
                'trestbps': 120,
                'chol': 240,
                'fbs': 0,
                'restecg': 0,
                'thalach': 150,
                'exang': 0,
                'oldpeak': 1.5,
                'slope': 1,
                'ca': 0,
                'thal': 2
            }
            
            make_predictions(predictor, sample)
        
        if args.app:
            os.system("streamlit run app/app.py")
        
        if args.api:
            os.system("python api/api.py")
        
        logger.info("All operations completed successfully")
    
    except Exception as e:
        logger.error(f"Error: {e}")
        raise

if __name__ == "__main__":
    main()
