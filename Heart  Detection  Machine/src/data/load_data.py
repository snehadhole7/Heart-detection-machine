"""
Data loading module
"""
import pandas as pd
import numpy as np
from pathlib import Path
from src.config.config import CONFIG
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class DataLoader:
    """Data loader class"""
    
    def __init__(self, data_path=None):
        """
        Initialize data loader
        
        Args:
            data_path: Path to data file
        """
        self.data_path = data_path or CONFIG.RAW_DATA_FILE
        self.data = None
    
    def load_csv(self, filepath=None):
        """
        Load CSV file
        
        Args:
            filepath: Path to CSV file
        
        Returns:
            pd.DataFrame: Loaded data
        """
        try:
            filepath = filepath or self.data_path
            if not Path(filepath).exists():
                logger.error(f"File not found: {filepath}")
                return None
            
            self.data = pd.read_csv(filepath)
            logger.info(f"Successfully loaded data from {filepath}")
            logger.info(f"Data shape: {self.data.shape}")
            return self.data
        except Exception as e:
            logger.error(f"Error loading CSV file {filepath}: {e}")
            return None
    
    def get_data_info(self):
        """Get data information"""
        if self.data is None:
            return None
        
        info = {
            'shape': self.data.shape,
            'columns': self.data.columns.tolist(),
            'dtypes': self.data.dtypes.to_dict(),
            'missing_values': self.data.isnull().sum().to_dict(),
            'duplicates': self.data.duplicated().sum(),
            'memory_usage': self.data.memory_usage(deep=True).sum() / 1024 ** 2  # MB
        }
        return info
    
    def get_basic_statistics(self):
        """Get basic statistics"""
        if self.data is None:
            return None
        
        return self.data.describe().to_dict()
    
    def split_features_target(self, target_column=None):
        """
        Split features and target
        
        Args:
            target_column: Target column name
        
        Returns:
            tuple: Features and target
        """
        if self.data is None:
            logger.error("Data not loaded")
            return None, None
        
        target_column = target_column or CONFIG.TARGET
        try:
            X = self.data.drop(target_column, axis=1)
            y = self.data[target_column]
            return X, y
        except Exception as e:
            logger.error(f"Error splitting features and target: {e}")
            return None, None

def generate_sample_data(output_path=None, n_samples=303):
    """
    Generate sample heart disease data
    
    Args:
        output_path: Path to save the data
        n_samples: Number of samples
    
    Returns:
        pd.DataFrame: Generated data
    """
    output_path = output_path or CONFIG.RAW_DATA_FILE
    
    np.random.seed(42)
    
    data = {
        'age': np.random.randint(29, 77, n_samples),
        'sex': np.random.randint(0, 2, n_samples),
        'cp': np.random.randint(0, 4, n_samples),
        'trestbps': np.random.randint(90, 200, n_samples),
        'chol': np.random.randint(126, 564, n_samples),
        'fbs': np.random.randint(0, 2, n_samples),
        'restecg': np.random.randint(0, 3, n_samples),
        'thalach': np.random.randint(71, 202, n_samples),
        'exang': np.random.randint(0, 2, n_samples),
        'oldpeak': np.random.uniform(0, 6.2, n_samples),
        'slope': np.random.randint(0, 3, n_samples),
        'ca': np.random.randint(0, 4, n_samples),
        'thal': np.random.randint(0, 3, n_samples),
        'target': np.random.randint(0, 2, n_samples)
    }
    
    df = pd.DataFrame(data)
    
    # Save to CSV
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    logger.info(f"Generated sample data with {n_samples} samples saved to {output_path}")
    
    return df
