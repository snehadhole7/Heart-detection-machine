"""
Feature engineering module
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class FeatureEngineer:
    """Feature engineer class"""
    
    def __init__(self):
        """Initialize feature engineer"""
        self.poly = None
    
    def create_polynomial_features(self, X, degree=2, fit=True):
        """
        Create polynomial features
        
        Args:
            X: Input features
            degree: Degree of polynomial features
            fit: Whether to fit the transformer
        
        Returns:
            np.ndarray: Features with polynomial features
        """
        try:
            if fit:
                self.poly = PolynomialFeatures(degree=degree, include_bias=False)
                X_poly = self.poly.fit_transform(X)
            else:
                X_poly = self.poly.transform(X)
            
            logger.info(f"Created polynomial features with degree {degree}")
            return X_poly
        except Exception as e:
            logger.error(f"Error creating polynomial features: {e}")
            return X
    
    def create_interaction_features(self, X, features=None):
        """
        Create interaction features
        
        Args:
            X: Input features
            features: List of feature indices for interaction
        
        Returns:
            pd.DataFrame: Features with interaction features
        """
        try:
            if isinstance(X, np.ndarray):
                X = pd.DataFrame(X)
            
            X_copy = X.copy()
            
            if features is None:
                features = [(i, j) for i in range(X.shape[1]) for j in range(i+1, X.shape[1])]
            
            for i, j in features:
                col_name = f"interaction_{i}_{j}"
                X_copy[col_name] = X.iloc[:, i] * X.iloc[:, j]
            
            logger.info(f"Created {len(features)} interaction features")
            return X_copy
        except Exception as e:
            logger.error(f"Error creating interaction features: {e}")
            return X
    
    def create_ratio_features(self, X, numerator_idx, denominator_idx):
        """
        Create ratio features
        
        Args:
            X: Input features
            numerator_idx: Index of numerator feature
            denominator_idx: Index of denominator feature
        
        Returns:
            pd.DataFrame: Features with ratio features
        """
        try:
            if isinstance(X, np.ndarray):
                X = pd.DataFrame(X)
            
            X_copy = X.copy()
            
            # Avoid division by zero
            denominator = X.iloc[:, denominator_idx].replace(0, 1)
            X_copy[f"ratio_{numerator_idx}_{denominator_idx}"] = X.iloc[:, numerator_idx] / denominator
            
            logger.info(f"Created ratio feature: {numerator_idx} / {denominator_idx}")
            return X_copy
        except Exception as e:
            logger.error(f"Error creating ratio features: {e}")
            return X
    
    def create_binned_features(self, X, feature_idx, bins=5):
        """
        Create binned features
        
        Args:
            X: Input features
            feature_idx: Index of feature to bin
            bins: Number of bins
        
        Returns:
            pd.DataFrame: Features with binned features
        """
        try:
            if isinstance(X, np.ndarray):
                X = pd.DataFrame(X)
            
            X_copy = X.copy()
            X_copy[f"binned_{feature_idx}"] = pd.cut(X.iloc[:, feature_idx], bins=bins, labels=False)
            
            logger.info(f"Created binned feature for feature {feature_idx} with {bins} bins")
            return X_copy
        except Exception as e:
            logger.error(f"Error creating binned features: {e}")
            return X
    
    def select_features_by_variance(self, X, threshold=0.01):
        """
        Select features by variance threshold
        
        Args:
            X: Input features
            threshold: Variance threshold
        
        Returns:
            pd.DataFrame: Filtered features
        """
        from sklearn.feature_selection import VarianceThreshold
        
        try:
            var_threshold = VarianceThreshold(threshold=threshold)
            X_filtered = var_threshold.fit_transform(X)
            
            logger.info(f"Selected {X_filtered.shape[1]} features using variance threshold")
            return X_filtered
        except Exception as e:
            logger.error(f"Error selecting features by variance: {e}")
            return X
    
    def select_features_by_importance(self, X, y, model_type='rf', n_features=10):
        """
        Select features by importance
        
        Args:
            X: Input features
            y: Target variable
            model_type: Model type for importance calculation
            n_features: Number of features to select
        
        Returns:
            pd.DataFrame: Top features
        """
        try:
            if model_type == 'rf':
                from sklearn.ensemble import RandomForestClassifier
                model = RandomForestClassifier(random_state=42)
            elif model_type == 'xgb':
                from xgboost import XGBClassifier
                model = XGBClassifier(random_state=42)
            else:
                logger.warning(f"Unknown model type: {model_type}")
                return X
            
            model.fit(X, y)
            importance = model.feature_importances_
            
            # Get top n features
            top_indices = np.argsort(importance)[-n_features:][::-1]
            
            if isinstance(X, pd.DataFrame):
                X_selected = X.iloc[:, top_indices]
            else:
                X_selected = X[:, top_indices]
            
            logger.info(f"Selected {n_features} features using {model_type} importance")
            return X_selected
        except Exception as e:
            logger.error(f"Error selecting features by importance: {e}")
            return X
