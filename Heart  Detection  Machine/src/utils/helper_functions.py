"""
Helper functions module
"""
import numpy as np
import pandas as pd
from sklearn.metrics import confusion_matrix, classification_report
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

def load_pickle(filepath):
    """Load pickle file"""
    import pickle
    try:
        with open(filepath, 'rb') as f:
            return pickle.load(f)
    except Exception as e:
        logger.error(f"Error loading pickle file {filepath}: {e}")
        return None

def save_pickle(data, filepath):
    """Save data to pickle file"""
    import pickle
    try:
        filepath.parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, 'wb') as f:
            pickle.dump(data, f)
        logger.info(f"Successfully saved pickle to {filepath}")
    except Exception as e:
        logger.error(f"Error saving pickle file {filepath}: {e}")

def evaluate_model(y_true, y_pred, y_pred_proba=None):
    """
    Evaluate model performance
    
    Args:
        y_true: True labels
        y_pred: Predicted labels
        y_pred_proba: Predicted probabilities (optional)
    
    Returns:
        dict: Evaluation metrics
    """
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
    
    metrics = {
        'accuracy': accuracy_score(y_true, y_pred),
        'precision': precision_score(y_true, y_pred, zero_division=0),
        'recall': recall_score(y_true, y_pred, zero_division=0),
        'f1': f1_score(y_true, y_pred, zero_division=0),
    }
    
    if y_pred_proba is not None:
        metrics['roc_auc'] = roc_auc_score(y_true, y_pred_proba)
    
    metrics['confusion_matrix'] = confusion_matrix(y_true, y_pred).tolist()
    metrics['classification_report'] = classification_report(y_true, y_pred, zero_division=0)
    
    return metrics

def get_feature_importance(model, feature_names):
    """
    Get feature importance from model
    
    Args:
        model: Trained model
        feature_names: List of feature names
    
    Returns:
        pd.DataFrame: Feature importance dataframe
    """
    try:
        if hasattr(model, 'feature_importances_'):
            importance = model.feature_importances_
        elif hasattr(model, 'coef_'):
            importance = np.abs(model.coef_[0])
        else:
            logger.warning("Model does not have feature importance")
            return None
        
        importance_df = pd.DataFrame({
            'feature': feature_names,
            'importance': importance
        }).sort_values('importance', ascending=False)
        
        return importance_df
    except Exception as e:
        logger.error(f"Error getting feature importance: {e}")
        return None

def validate_prediction_input(X, expected_features):
    """
    Validate prediction input
    
    Args:
        X: Input data
        expected_features: Expected feature names
    
    Returns:
        bool: Validation result
    """
    if isinstance(X, dict):
        return set(X.keys()) == set(expected_features)
    elif isinstance(X, pd.DataFrame):
        return list(X.columns) == expected_features
    elif isinstance(X, np.ndarray):
        return X.shape[1] == len(expected_features)
    return False

def convert_prediction_to_dict(features, prediction, probability):
    """
    Convert prediction to dictionary format
    
    Args:
        features: Input features
        prediction: Model prediction
        probability: Prediction probability
    
    Returns:
        dict: Formatted prediction output
    """
    return {
        'input_features': features,
        'prediction': int(prediction),
        'has_heart_disease': bool(prediction),
        'risk_probability': float(probability),
        'confidence_level': 'High' if probability > 0.8 else 'Medium' if probability > 0.5 else 'Low'
    }
