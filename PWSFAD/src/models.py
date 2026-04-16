"""
Model definitions and training utilities for Alzheimer's disease detection.
"""

import numpy as np
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.model_selection import cross_val_score, GridSearchCV


class AlzheimersDetectionModel:
    """Base class for Alzheimer's disease detection models."""
    
    def __init__(self, model_type='random_forest', random_state=42):
        """
        Initialize model.
        
        Parameters
        ----------
        model_type : str
            Type of model ('logistic_regression', 'random_forest', 
            'gradient_boosting', 'svm')
        random_state : int
            Random seed for reproducibility
        """
        self.model_type = model_type
        self.random_state = random_state
        self.model = self._create_model()
        self.is_trained = False
    
    def _create_model(self):
        """Create and return model based on model_type."""
        if self.model_type == 'logistic_regression':
            return LogisticRegression(random_state=self.random_state, max_iter=1000)
        elif self.model_type == 'random_forest':
            return RandomForestClassifier(
                n_estimators=100, 
                random_state=self.random_state,
                n_jobs=-1
            )
        elif self.model_type == 'gradient_boosting':
            return GradientBoostingClassifier(
                n_estimators=100, 
                random_state=self.random_state
            )
        elif self.model_type == 'svm':
            return SVC(kernel='rbf', random_state=self.random_state, probability=True)
        else:
            raise ValueError(f"Unknown model type: {self.model_type}")
    
    def train(self, X_train, y_train):
        """
        Train the model.
        
        Parameters
        ----------
        X_train : np.ndarray
            Training features
        y_train : np.ndarray
            Training labels
        """
        self.model.fit(X_train, y_train)
        self.is_trained = True
    
    def predict(self, X):
        """
        Make predictions.
        
        Parameters
        ----------
        X : np.ndarray
            Features for prediction
            
        Returns
        -------
        np.ndarray
            Predicted labels
        """
        if not self.is_trained:
            raise RuntimeError("Model must be trained before making predictions")
        return self.model.predict(X)
    
    def predict_proba(self, X):
        """
        Get prediction probabilities.
        
        Parameters
        ----------
        X : np.ndarray
            Features for prediction
            
        Returns
        -------
        np.ndarray
            Prediction probabilities
        """
        if not self.is_trained:
            raise RuntimeError("Model must be trained before making predictions")
        
        if hasattr(self.model, 'predict_proba'):
            return self.model.predict_proba(X)
        else:
            raise RuntimeError(f"{self.model_type} does not support predict_proba")
    
    def cross_validate(self, X_train, y_train, cv=5):
        """
        Perform cross-validation.
        
        Parameters
        ----------
        X_train : np.ndarray
            Training features
        y_train : np.ndarray
            Training labels
        cv : int
            Number of cross-validation folds
            
        Returns
        -------
        dict
            Cross-validation scores
        """
        scores = cross_val_score(self.model, X_train, y_train, cv=cv, scoring='accuracy')
        return {
            'scores': scores,
            'mean': scores.mean(),
            'std': scores.std()
        }
    
    def save_model(self, filepath):
        """
        Save model to disk.
        
        Parameters
        ----------
        filepath : str
            Path to save the model
        """
        joblib.dump(self.model, filepath)
    
    def load_model(self, filepath):
        """
        Load model from disk.
        
        Parameters
        ----------
        filepath : str
            Path to load the model from
        """
        self.model = joblib.load(filepath)
        self.is_trained = True


class ModelEnsemble:
    """Ensemble of multiple models."""
    
    def __init__(self, models):
        """
        Initialize ensemble.
        
        Parameters
        ----------
        models : list
            List of AlzheimersDetectionModel instances
        """
        self.models = models
    
    def train(self, X_train, y_train):
        """Train all models in ensemble."""
        for model in self.models:
            model.train(X_train, y_train)
    
    def predict_ensemble(self, X):
        """
        Make predictions using ensemble voting.
        
        Parameters
        ----------
        X : np.ndarray
            Features for prediction
            
        Returns
        -------
        np.ndarray
            Ensemble predictions
        """
        predictions = np.column_stack([model.predict(X) for model in self.models])
        return np.apply_along_axis(
            lambda x: np.bincount(x.astype(int)).argmax(), axis=1, arr=predictions
        )
    
    def predict_proba_ensemble(self, X):
        """
        Get ensemble prediction probabilities (average).
        
        Parameters
        ----------
        X : np.ndarray
            Features for prediction
            
        Returns
        -------
        np.ndarray
            Averaged prediction probabilities
        """
        probas = np.array([model.predict_proba(X) for model in self.models])
        return probas.mean(axis=0)
