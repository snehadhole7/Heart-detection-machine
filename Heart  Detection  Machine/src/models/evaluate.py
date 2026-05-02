"""
Model evaluation module
"""
import numpy as np
import pandas as pd
from sklearn.metrics import (accuracy_score, precision_score, recall_score, 
                            f1_score, roc_auc_score, roc_curve, auc,
                            confusion_matrix, classification_report, 
                            matthews_corrcoef, cohen_kappa_score)
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class ModelEvaluator:
    """Model evaluator class"""
    
    def __init__(self, model):
        """
        Initialize evaluator
        
        Args:
            model: Trained model
        """
        self.model = model
        self.metrics = {}
    
    def evaluate(self, X_test, y_test):
        """
        Evaluate model on test set
        
        Args:
            X_test: Test features
            y_test: Test target
        
        Returns:
            dict: Evaluation metrics
        """
        try:
            y_pred = self.model.predict(X_test)
            y_pred_proba = self.model.predict_proba(X_test)[:, 1]
            
            self.metrics = {
                'accuracy': accuracy_score(y_test, y_pred),
                'precision': precision_score(y_test, y_pred, zero_division=0),
                'recall': recall_score(y_test, y_pred, zero_division=0),
                'f1': f1_score(y_test, y_pred, zero_division=0),
                'roc_auc': roc_auc_score(y_test, y_pred_proba),
                'matthews_corrcoef': matthews_corrcoef(y_test, y_pred),
                'cohen_kappa': cohen_kappa_score(y_test, y_pred),
                'confusion_matrix': confusion_matrix(y_test, y_pred).tolist(),
                'classification_report': classification_report(y_test, y_pred, zero_division=0)
            }
            
            logger.info("Model evaluation completed")
            logger.info(f"Accuracy: {self.metrics['accuracy']:.4f}")
            logger.info(f"ROC AUC: {self.metrics['roc_auc']:.4f}")
            
            return self.metrics
        except Exception as e:
            logger.error(f"Error evaluating model: {e}")
            return None
    
    def get_roc_curve(self, X_test, y_test):
        """
        Get ROC curve data
        
        Args:
            X_test: Test features
            y_test: Test target
        
        Returns:
            dict: ROC curve data
        """
        try:
            y_pred_proba = self.model.predict_proba(X_test)[:, 1]
            fpr, tpr, thresholds = roc_curve(y_test, y_pred_proba)
            roc_auc = auc(fpr, tpr)
            
            return {
                'fpr': fpr.tolist(),
                'tpr': tpr.tolist(),
                'thresholds': thresholds.tolist(),
                'auc': float(roc_auc)
            }
        except Exception as e:
            logger.error(f"Error getting ROC curve: {e}")
            return None
    
    def get_confusion_matrix_interpretation(self):
        """Get interpretation of confusion matrix"""
        try:
            cm = np.array(self.metrics['confusion_matrix'])
            tn, fp, fn, tp = cm.ravel()
            
            interpretation = {
                'true_negatives': int(tn),
                'false_positives': int(fp),
                'false_negatives': int(fn),
                'true_positives': int(tp),
                'specificity': float(tn / (tn + fp)) if (tn + fp) > 0 else 0,
                'sensitivity': float(tp / (tp + fn)) if (tp + fn) > 0 else 0
            }
            
            return interpretation
        except Exception as e:
            logger.error(f"Error interpreting confusion matrix: {e}")
            return None
    
    def get_metrics_dataframe(self):
        """Get metrics as dataframe"""
        try:
            metrics_df = pd.DataFrame({
                'Metric': list(self.metrics.keys()),
                'Value': list(self.metrics.values())
            })
            return metrics_df
        except Exception as e:
            logger.error(f"Error creating metrics dataframe: {e}")
            return None
    
    def print_metrics(self):
        """Print metrics in readable format"""
        try:
            print("\n" + "="*50)
            print("MODEL EVALUATION METRICS")
            print("="*50)
            for key, value in self.metrics.items():
                if key not in ['confusion_matrix']:
                    if isinstance(value, float):
                        print(f"{key}: {value:.4f}")
                    else:
                        print(f"{key}:\n{value}")
            print("="*50 + "\n")
        except Exception as e:
            logger.error(f"Error printing metrics: {e}")

class PredictionAnalyzer:
    """Analyzer for model predictions"""
    
    @staticmethod
    def analyze_prediction_confidence(model, X):
        """
        Analyze prediction confidence
        
        Args:
            model: Trained model
            X: Features
        
        Returns:
            dict: Confidence analysis
        """
        try:
            y_pred = model.predict(X)
            y_pred_proba = model.predict_proba(X)
            
            confidences = np.max(y_pred_proba, axis=1)
            
            analysis = {
                'mean_confidence': float(np.mean(confidences)),
                'min_confidence': float(np.min(confidences)),
                'max_confidence': float(np.max(confidences)),
                'std_confidence': float(np.std(confidences)),
                'high_confidence_samples': int(np.sum(confidences > 0.8)),
                'low_confidence_samples': int(np.sum(confidences < 0.6))
            }
            
            return analysis
        except Exception as e:
            logger.error(f"Error analyzing prediction confidence: {e}")
            return None
    
    @staticmethod
    def identify_difficult_samples(model, X, y, threshold=0.6):
        """
        Identify difficult samples for the model
        
        Args:
            model: Trained model
            X: Features
            y: True labels
            threshold: Confidence threshold
        
        Returns:
            pd.DataFrame: Difficult samples
        """
        try:
            y_pred = model.predict(X)
            y_pred_proba = model.predict_proba(X)
            
            confidences = np.max(y_pred_proba, axis=1)
            
            # Samples with low confidence or incorrect predictions
            difficult_mask = (confidences < threshold) | (y_pred != y)
            difficult_indices = np.where(difficult_mask)[0]
            
            return {
                'indices': difficult_indices.tolist(),
                'count': len(difficult_indices),
                'percentage': float(len(difficult_indices) / len(y) * 100)
            }
        except Exception as e:
            logger.error(f"Error identifying difficult samples: {e}")
            return None
