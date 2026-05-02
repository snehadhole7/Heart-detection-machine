"""
Model training module
"""
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from src.config.config import CONFIG
from src.utils.logger import setup_logger
from src.utils.helper_functions import save_pickle

logger = setup_logger(__name__)

class ModelTrainer:
    """Model trainer class"""
    
    def __init__(self, model_type=None):
        """
        Initialize model trainer
        
        Args:
            model_type: Type of model to train
        """
        self.model_type = model_type or CONFIG.MODEL_TYPE
        self.model = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
    
    def create_model(self):
        """Create model based on model type"""
        if self.model_type == 'random_forest':
            self.model = RandomForestClassifier(
                n_estimators=300,
                max_depth=15,
                min_samples_split=2,
                min_samples_leaf=1,
                max_features='sqrt',
                random_state=CONFIG.RANDOM_STATE,
                n_jobs=1,
                class_weight='balanced'
            )
        elif self.model_type == 'xgboost':
            from xgboost import XGBClassifier
            self.model = XGBClassifier(
                n_estimators=200,
                max_depth=7,
                learning_rate=0.05,
                subsample=0.8,
                colsample_bytree=0.8,
                random_state=CONFIG.RANDOM_STATE,
                scale_pos_weight=1
            )
        elif self.model_type == 'svm':
            self.model = SVC(
                kernel='rbf',
                C=10,
                gamma='scale',
                random_state=CONFIG.RANDOM_STATE,
                probability=True
            )
        elif self.model_type == 'logistic_regression':
            self.model = LogisticRegression(
                max_iter=2000,
                solver='lbfgs',
                random_state=CONFIG.RANDOM_STATE,
                class_weight='balanced'
            )
        elif self.model_type == 'neural_network':
            self.model = MLPClassifier(
                hidden_layer_sizes=(128, 64, 32),
                max_iter=2000,
                learning_rate='adaptive',
                random_state=CONFIG.RANDOM_STATE,
                alpha=0.0001
            )
        elif self.model_type == 'gradient_boosting':
            self.model = GradientBoostingClassifier(
                n_estimators=200,
                max_depth=6,
                learning_rate=0.05,
                subsample=0.8,
                random_state=CONFIG.RANDOM_STATE
            )
        elif self.model_type == 'ensemble':
            # Create an ensemble of multiple models
            from sklearn.ensemble import VotingClassifier
            rf = RandomForestClassifier(n_estimators=200, max_depth=12, random_state=CONFIG.RANDOM_STATE, n_jobs=1)
            gb = GradientBoostingClassifier(n_estimators=200, max_depth=6, random_state=CONFIG.RANDOM_STATE)
            lr = LogisticRegression(max_iter=2000, solver='lbfgs', random_state=CONFIG.RANDOM_STATE, class_weight='balanced')
            self.model = VotingClassifier(
                estimators=[('rf', rf), ('gb', gb), ('lr', lr)],
                voting='soft'
            )
        else:
            logger.error(f"Unknown model type: {self.model_type}")
            return None
        
        logger.info(f"Created {self.model_type} model")
        return self.model
    
    def _create_xgb_model(self):
        """Create XGBoost model"""
        from xgboost import XGBClassifier
        return XGBClassifier(
            n_estimators=200,
            max_depth=7,
            learning_rate=0.05,
            subsample=0.8,
            colsample_bytree=0.8,
            random_state=CONFIG.RANDOM_STATE
        )
    
    def split_data(self, X, y, test_size=None, validation_size=None):
        """
        Split data into train, validation, and test sets
        
        Args:
            X: Features
            y: Target
            test_size: Test set size
            validation_size: Validation set size
        
        Returns:
            tuple: Split data
        """
        test_size = test_size or CONFIG.TEST_SIZE
        validation_size = validation_size or CONFIG.VALIDATION_SIZE
        
        # Split into train and test
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=test_size, random_state=CONFIG.RANDOM_STATE
        )
        
        logger.info(f"Data split - Train: {self.X_train.shape[0]}, Test: {self.X_test.shape[0]}")
        
        return self.X_train, self.X_test, self.y_train, self.y_test
    
    def train(self, X_train=None, y_train=None):
        """
        Train the model
        
        Args:
            X_train: Training features
            y_train: Training target
        
        Returns:
            model: Trained model
        """
        try:
            X_train = X_train if X_train is not None else self.X_train
            y_train = y_train if y_train is not None else self.y_train
            
            if X_train is None or y_train is None:
                logger.error("Training data not provided")
                return None
            
            if self.model is None:
                self.create_model()
            
            logger.info(f"Training {self.model_type} model...")
            self.model.fit(X_train, y_train)
            logger.info("Model training completed")
            
            return self.model
        except Exception as e:
            logger.error(f"Error training model: {e}")
            raise
    
    def cross_validate(self, X, y, cv=5):
        """
        Perform cross-validation
        
        Args:
            X: Features
            y: Target
            cv: Number of folds
        
        Returns:
            dict: Cross-validation scores
        """
        try:
            if self.model is None:
                self.create_model()
            
            scores = cross_val_score(self.model, X, y, cv=cv, scoring='accuracy')
            
            cv_results = {
                'scores': scores.tolist(),
                'mean': float(scores.mean()),
                'std': float(scores.std())
            }
            
            logger.info(f"Cross-validation scores: {cv_results}")
            return cv_results
        except Exception as e:
            logger.error(f"Error in cross-validation: {e}")
            return None
    
    def hyperparameter_tuning(self, X, y, param_grid, cv=5):
        """
        Perform hyperparameter tuning
        
        Args:
            X: Features
            y: Target
            param_grid: Parameter grid for tuning
            cv: Number of folds
        
        Returns:
            dict: Best parameters and score
        """
        try:
            if self.model is None:
                self.create_model()
            
            grid_search = GridSearchCV(
                self.model, param_grid, cv=cv, n_jobs=1, verbose=1
            )
            grid_search.fit(X, y)
            
            self.model = grid_search.best_estimator_
            
            tuning_results = {
                'best_params': grid_search.best_params_,
                'best_score': float(grid_search.best_score_)
            }
            
            logger.info(f"Best parameters: {tuning_results['best_params']}")
            logger.info(f"Best score: {tuning_results['best_score']}")
            
            return tuning_results
        except Exception as e:
            logger.error(f"Error in hyperparameter tuning: {e}")
            return None
    
    def save_model(self, filepath=None):
        """
        Save trained model
        
        Args:
            filepath: Path to save model
        
        Returns:
            bool: Success status
        """
        filepath = filepath or CONFIG.TRAINED_MODEL_PATH
        
        try:
            if self.model is None:
                logger.error("No model to save")
                return False
            
            save_pickle(self.model, filepath)
            return True
        except Exception as e:
            logger.error(f"Error saving model: {e}")
            return False
