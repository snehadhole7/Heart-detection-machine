"""
Model prediction module
"""
import numpy as np
import pandas as pd
from src.config.config import CONFIG
from src.utils.logger import setup_logger
from src.utils.helper_functions import load_pickle, validate_prediction_input

logger = setup_logger(__name__)

class ModelPredictor:
    """Model predictor class"""
    
    def __init__(self, model_path=None):
        """
        Initialize predictor
        
        Args:
            model_path: Path to trained model
        """
        self.model_path = model_path or CONFIG.TRAINED_MODEL_PATH
        self.model = None
        self.scaler = None
        self.feature_names = CONFIG.FEATURES
        self.load_model()

    def _prepare_features(self, X):
        """Convert supported input formats into the feature array used by the model."""
        if isinstance(X, dict):
            X = pd.DataFrame([X])
        elif isinstance(X, list):
            X = pd.DataFrame(X, columns=self.feature_names)

        if isinstance(X, pd.DataFrame):
            X = X[self.feature_names].to_numpy()

        return X

    def _risk_from_clinical_score(self, clinical_score):
        """Classify risk from the values entered in the form."""
        if clinical_score >= 16:
            return "very_high", "Very High", 0.90
        if clinical_score >= 8:
            return "high", "High", 0.70
        if clinical_score >= 4:
            return "moderate", "Moderate", 0.45
        return "low", "Normal / Low", 0.20

    def _clinical_risk_score(self, features_dict):
        """Calculate a simple clinical risk score from entered health values."""
        score = 0

        trestbps = features_dict.get('trestbps', 0)
        chol = features_dict.get('chol', 0)
        fbs = features_dict.get('fbs', 0)
        exang = features_dict.get('exang', 0)
        ca = features_dict.get('ca', 0)
        thal = features_dict.get('thal', 0)
        oldpeak = features_dict.get('oldpeak', 0)
        cp = features_dict.get('cp', 0)
        age = features_dict.get('age', 0)
        restecg = features_dict.get('restecg', 0)
        thalach = features_dict.get('thalach', 0)

        if trestbps > 150:
            score += 3
        elif trestbps > 130:
            score += 1

        if chol > 300:
            score += 3
        elif chol > 200:
            score += 1

        if fbs == 1:
            score += 3
        if exang == 1:
            score += 2

        if ca >= 3:
            score += 3
        elif ca == 2:
            score += 2
        elif ca == 1:
            score += 1

        if thal >= 2:
            score += 2

        if oldpeak > 3:
            score += 2
        elif oldpeak > 1:
            score += 1

        if cp == 3:
            score += 2
        elif cp >= 1:
            score += 1

        if age > 65:
            score += 2
        elif age > 55:
            score += 1

        if restecg >= 2:
            score += 1
        if thalach and thalach < 90:
            score += 1

        return score

    def _display_probability(self, model_probability, clinical_score):
        """Return a probability that matches the clinical risk category."""
        risk_code, risk_label, category_probability = self._risk_from_clinical_score(clinical_score)

        if risk_code == "low":
            return min(model_probability, 0.34), risk_code, risk_label
        if risk_code == "moderate":
            return min(max(model_probability, category_probability), 0.64), risk_code, risk_label
        if risk_code == "high":
            return min(max(model_probability, category_probability), 0.84), risk_code, risk_label
        return max(model_probability, category_probability), risk_code, risk_label
    
    def load_model(self):
        """Load trained model"""
        try:
            self.model = load_pickle(self.model_path)
            if self.model is None:
                logger.warning("Could not load model")
            else:
                logger.info("Model loaded successfully")
        except Exception as e:
            logger.error(f"Error loading model: {e}")
    
    def load_scaler(self, scaler_path=None):
        """
        Load scaler
        
        Args:
            scaler_path: Path to scaler
        """
        scaler_path = scaler_path or CONFIG.SCALER_PATH
        try:
            self.scaler = load_pickle(scaler_path)
            logger.info("Scaler loaded successfully")
        except Exception as e:
            logger.warning(f"Could not load scaler: {e}")
    
    def predict(self, X):
        """
        Make predictions
        
        Args:
            X: Input features
        
        Returns:
            np.ndarray: Predictions
        """
        try:
            if self.model is None:
                logger.error("Model not loaded")
                return None
            
            X = self._prepare_features(X)
            
            predictions = self.model.predict(X)
            return predictions
        except Exception as e:
            logger.error(f"Error making predictions: {e}")
            return None
    
    def predict_proba(self, X):
        """
        Get prediction probabilities
        
        Args:
            X: Input features
        
        Returns:
            np.ndarray: Prediction probabilities
        """
        try:
            if self.model is None:
                logger.error("Model not loaded")
                return None
            
            X = self._prepare_features(X)
            
            probabilities = self.model.predict_proba(X)
            return probabilities
        except Exception as e:
            logger.error(f"Error getting prediction probabilities: {e}")
            return None
    
    def predict_single(self, features_dict):
        """
        Predict for a single sample
        
        Args:
            features_dict: Dictionary of features
        
        Returns:
            dict: Prediction result
        """
        try:
            # Validate input
            if not validate_prediction_input(features_dict, self.feature_names):
                logger.error(f"Invalid input format. Expected features: {self.feature_names}")
                return None
            
            X = self._prepare_features(features_dict)
            
            # Make prediction
            prediction = self.model.predict(X)[0]
            probability = self.model.predict_proba(X)[0]
            
            model_probability_disease = float(probability[1])
            clinical_score = self._clinical_risk_score(features_dict)
            probability_disease, risk_code, risk_label = self._display_probability(
                model_probability_disease,
                clinical_score
            )
            result = {
                'input_features': features_dict,
                'prediction': int(probability_disease >= 0.5),
                'has_heart_disease': bool(probability_disease >= 0.5),
                'probability_no_disease': float(1 - probability_disease),
                'probability_disease': probability_disease,
                'model_probability_disease': model_probability_disease,
                'clinical_risk_score': clinical_score,
                'risk_level': risk_code,
                'risk_label': risk_label,
                'confidence': float(max(probability_disease, 1 - probability_disease)),
                'confidence_level': risk_label,
                # Include all features for risk analysis
                'age': features_dict.get('age', 0),
                'sex': features_dict.get('sex', 0),
                'cp': features_dict.get('cp', 0),
                'trestbps': features_dict.get('trestbps', 0),
                'chol': features_dict.get('chol', 0),
                'fbs': features_dict.get('fbs', 0),
                'restecg': features_dict.get('restecg', 0),
                'thalach': features_dict.get('thalach', 0),
                'exang': features_dict.get('exang', 0),
                'oldpeak': features_dict.get('oldpeak', 0),
                'slope': features_dict.get('slope', 0),
                'ca': features_dict.get('ca', 0),
                'thal': features_dict.get('thal', 0)
            }
            
            return result
        except Exception as e:
            logger.error(f"Error in single prediction: {e}")
            return None
    
    def predict_batch(self, X):
        """
        Make batch predictions
        
        Args:
            X: Input features
        
        Returns:
            pd.DataFrame: Predictions with probabilities
        """
        try:
            if isinstance(X, list):
                X = pd.DataFrame(X, columns=self.feature_names)

            X = self._prepare_features(X)
            
            predictions = self.model.predict(X)
            probabilities = self.model.predict_proba(X)
            
            results_df = pd.DataFrame({
                'prediction': predictions,
                'probability_no_disease': probabilities[:, 0],
                'probability_disease': probabilities[:, 1],
                'confidence': np.max(probabilities, axis=1)
            })
            
            logger.info(f"Batch prediction completed for {len(predictions)} samples")
            return results_df
        except Exception as e:
            logger.error(f"Error in batch prediction: {e}")
            return None
    
    def explain_prediction(self, features_dict):
        """
        Explain prediction (feature importance approach)
        
        Args:
            features_dict: Dictionary of features
        
        Returns:
            dict: Prediction explanation
        """
        try:
            X = self._prepare_features(features_dict)
            prediction = self.model.predict(X)[0]
            probability = self.model.predict_proba(X)[0]
            
            # Get feature importance if available
            explanation = {
                'prediction': bool(prediction),
                'confidence': float(np.max(probability))
            }
            
            if hasattr(self.model, 'feature_importances_'):
                importance = self.model.feature_importances_
                feature_importance_dict = dict(zip(self.feature_names, importance))
                explanation['top_influential_features'] = sorted(
                    feature_importance_dict.items(),
                    key=lambda x: x[1],
                    reverse=True
                )[:5]
            
            return explanation
        except Exception as e:
            logger.error(f"Error explaining prediction: {e}")
            return None
