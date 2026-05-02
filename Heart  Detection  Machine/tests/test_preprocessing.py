"""
Unit tests for data preprocessing
"""
import unittest
import numpy as np
import pandas as pd
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data.preprocessing import DataPreprocessor
from src.data.feature_engineering import FeatureEngineer

class TestDataPreprocessor(unittest.TestCase):
    """Test data preprocessor"""
    
    def setUp(self):
        """Setup test fixtures"""
        self.preprocessor = DataPreprocessor()
        
        # Create sample data
        np.random.seed(42)
        self.data = pd.DataFrame({
            'feature1': np.random.randn(100),
            'feature2': np.random.randn(100),
            'feature3': np.random.randn(100)
        })
    
    def test_remove_outliers_iqr(self):
        """Test outlier removal using IQR"""
        X = self.data.copy()
        initial_len = len(X)
        
        X_clean = self.preprocessor.remove_outliers(X, method='iqr', threshold=1.5)
        
        self.assertLessEqual(len(X_clean), initial_len)
    
    def test_scale_features_standard(self):
        """Test standard scaling"""
        X = self.data.copy()
        X_scaled = self.preprocessor.scale_features(X, method='standard')
        
        # Check if scaled properly
        self.assertAlmostEqual(np.mean(X_scaled), 0, places=1)

class TestFeatureEngineer(unittest.TestCase):
    """Test feature engineer"""
    
    def setUp(self):
        """Setup test fixtures"""
        self.engineer = FeatureEngineer()
        
        # Create sample data
        np.random.seed(42)
        self.X = pd.DataFrame(np.random.randn(100, 5))
    
    def test_create_polynomial_features(self):
        """Test polynomial feature creation"""
        X_poly = self.engineer.create_polynomial_features(self.X, degree=2)
        
        self.assertGreater(X_poly.shape[1], self.X.shape[1])
    
    def test_create_interaction_features(self):
        """Test interaction feature creation"""
        X_inter = self.engineer.create_interaction_features(self.X)
        
        self.assertGreater(X_inter.shape[1], self.X.shape[1])

if __name__ == '__main__':
    unittest.main()
