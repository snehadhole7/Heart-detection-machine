"""
Unit tests for model training and evaluation
"""
import unittest
import numpy as np
import pandas as pd
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.models.train import ModelTrainer
from src.models.evaluate import ModelEvaluator
from src.data.preprocessing import DataPreprocessor

class TestModelTraining(unittest.TestCase):
    """Test model training"""
    
    def setUp(self):
        """Setup test fixtures"""
        self.trainer = ModelTrainer(model_type='random_forest')
        
        # Create dummy data
        np.random.seed(42)
        X = np.random.randn(100, 13)
        y = np.random.randint(0, 2, 100)
        self.X = X
        self.y = y
    
    def test_create_model(self):
        """Test model creation"""
        model = self.trainer.create_model()
        self.assertIsNotNone(model)
    
    def test_split_data(self):
        """Test data splitting"""
        X_train, X_test, y_train, y_test = self.trainer.split_data(self.X, self.y)
        
        self.assertEqual(len(X_train) + len(X_test), len(self.X))
        self.assertGreater(len(X_train), len(X_test))
    
    def test_train_model(self):
        """Test model training"""
        self.trainer.create_model()
        self.trainer.split_data(self.X, self.y)
        model = self.trainer.train()
        
        self.assertIsNotNone(model)
        self.assertTrue(hasattr(model, 'predict'))

class TestModelEvaluation(unittest.TestCase):
    """Test model evaluation"""
    
    def setUp(self):
        """Setup test fixtures"""
        from sklearn.ensemble import RandomForestClassifier
        
        np.random.seed(42)
        X = np.random.randn(100, 13)
        y = np.random.randint(0, 2, 100)
        
        model = RandomForestClassifier(random_state=42)
        model.fit(X, y)
        
        self.evaluator = ModelEvaluator(model)
        self.X_test = X
        self.y_test = y
    
    def test_evaluate(self):
        """Test model evaluation"""
        metrics = self.evaluator.evaluate(self.X_test, self.y_test)
        
        self.assertIsNotNone(metrics)
        self.assertIn('accuracy', metrics)
        self.assertIn('precision', metrics)
        self.assertIn('recall', metrics)
        self.assertIn('f1', metrics)

class TestDataPreprocessing(unittest.TestCase):
    """Test data preprocessing"""
    
    def setUp(self):
        """Setup test fixtures"""
        self.preprocessor = DataPreprocessor()
        
        # Create dummy data
        np.random.seed(42)
        self.X = pd.DataFrame(np.random.randn(100, 13))
    
    def test_handle_missing_values(self):
        """Test missing value handling"""
        X = self.X.copy()
        X.loc[0, 0] = np.nan
        
        X_filled = self.preprocessor.handle_missing_values(X)
        self.assertEqual(X_filled.isnull().sum().sum(), 0)
    
    def test_remove_duplicates(self):
        """Test duplicate removal"""
        X = self.X.copy()
        X = pd.concat([X, X.iloc[0:5]])
        
        X_unique = self.preprocessor.remove_duplicates(X)
        self.assertLess(len(X_unique), len(X))
    
    def test_scale_features(self):
        """Test feature scaling"""
        X_scaled = self.preprocessor.scale_features(self.X)
        
        self.assertEqual(X_scaled.shape, self.X.shape)
        self.assertLess(np.abs(np.mean(X_scaled)), 1)

if __name__ == '__main__':
    unittest.main()
