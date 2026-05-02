"""
Data preprocessing module
"""
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.impute import SimpleImputer
from src.config.config import CONFIG
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class DataPreprocessor:
    """Data preprocessor class"""
    
    def __init__(self):
        """Initialize preprocessor"""
        self.scaler = None
        self.imputer = None
        self.feature_names = None
    
    def handle_missing_values(self, X, strategy=None):
        """
        Handle missing values
        
        Args:
            X: Input features
            strategy: Strategy for handling missing values (mean, median, drop)
        
        Returns:
            pd.DataFrame: Data with missing values handled
        """
        strategy = strategy or CONFIG.HANDLE_MISSING
        
        try:
            if not isinstance(X, pd.DataFrame):
                X = pd.DataFrame(X)
            
            if strategy == 'drop':
                X = X.dropna()
            else:
                self.imputer = SimpleImputer(strategy=strategy)
                X_imputed = self.imputer.fit_transform(X)
                X = pd.DataFrame(X_imputed, columns=X.columns)
            
            logger.info(f"Handled missing values using strategy: {strategy}")
            return X
        except Exception as e:
            logger.error(f"Error handling missing values: {e}")
            if not isinstance(X, pd.DataFrame):
                X = pd.DataFrame(X)
            return X
    
    def remove_duplicates(self, X):
        """
        Remove duplicate rows
        
        Args:
            X: Input features
        
        Returns:
            pd.DataFrame: Data without duplicates
        """
        initial_shape = X.shape
        X = X.drop_duplicates()
        logger.info(f"Removed {initial_shape[0] - X.shape[0]} duplicate rows")
        return X
    
    def remove_outliers(self, X, method='iqr', threshold=1.5):
        """
        Remove outliers
        
        Args:
            X: Input features
            method: Method for outlier detection (iqr, zscore)
            threshold: Threshold for outlier detection
        
        Returns:
            pd.DataFrame: Data without outliers
        """
        initial_shape = X.shape
        
        if method == 'iqr':
            Q1 = X.quantile(0.25)
            Q3 = X.quantile(0.75)
            IQR = Q3 - Q1
            X = X[~((X < (Q1 - threshold * IQR)) | (X > (Q3 + threshold * IQR))).any(axis=1)]
        
        elif method == 'zscore':
            from scipy import stats
            z_scores = np.abs(stats.zscore(X.select_dtypes(include=[np.number])))
            X = X[(z_scores < threshold).all(axis=1)]
        
        logger.info(f"Removed {initial_shape[0] - X.shape[0]} outliers using {method} method")
        return X
    
    def scale_features(self, X, method=None, fit=True):
        """
        Scale features
        
        Args:
            X: Input features
            method: Scaling method (standard, minmax)
            fit: Whether to fit the scaler
        
        Returns:
            np.ndarray: Scaled features
        """
        method = method or CONFIG.SCALING_METHOD
        
        try:
            if method == 'standard':
                if fit:
                    self.scaler = StandardScaler()
                    X_scaled = self.scaler.fit_transform(X)
                else:
                    X_scaled = self.scaler.transform(X)
            elif method == 'minmax':
                if fit:
                    self.scaler = MinMaxScaler()
                    X_scaled = self.scaler.fit_transform(X)
                else:
                    X_scaled = self.scaler.transform(X)
            else:
                logger.warning(f"Unknown scaling method: {method}")
                return X
            
            logger.info(f"Scaled features using {method} method")
            return X_scaled
        except Exception as e:
            logger.error(f"Error scaling features: {e}")
            return X
    
    def preprocess(self, X, y=None, fit=True):
        """
        Complete preprocessing pipeline
        
        Args:
            X: Input features
            y: Target variable (optional)
            fit: Whether to fit transformers
        
        Returns:
            tuple: Preprocessed X and y
        """
        try:
            # Ensure X is a DataFrame
            if not isinstance(X, pd.DataFrame):
                X = pd.DataFrame(X)
            
            self.feature_names = list(X.columns)
            
            # Keep track of original indices
            valid_indices = X.index.copy()
            
            # Handle missing values
            X = self.handle_missing_values(X)
            
            # Ensure X is a DataFrame after imputation
            if not isinstance(X, pd.DataFrame):
                X = pd.DataFrame(X, columns=self.feature_names)
            
            # Track valid indices after imputation
            valid_indices = X.index
            
            # Remove duplicates
            X = self.remove_duplicates(X)
            valid_indices = X.index
            
            # Remove outliers
            X = self.remove_outliers(X)
            valid_indices = X.index
            
            # Scale features
            X = self.scale_features(X, fit=fit)
            
            # Sync y with X (remove rows that were removed from X)
            if y is not None:
                if isinstance(y, pd.Series):
                    y = y.iloc[valid_indices]
                elif isinstance(y, (list, np.ndarray)):
                    y = np.array(y)[valid_indices.tolist()]
            
            logger.info("Preprocessing completed successfully")
            return X, y
        except Exception as e:
            logger.error(f"Error in preprocessing pipeline: {e}")
            return X, y
    
    def inverse_transform(self, X_scaled):
        """
        Inverse transform scaled features
        
        Args:
            X_scaled: Scaled features
        
        Returns:
            np.ndarray: Original scale features
        """
        if self.scaler is None:
            logger.warning("Scaler not fitted")
            return X_scaled
        
        return self.scaler.inverse_transform(X_scaled)
