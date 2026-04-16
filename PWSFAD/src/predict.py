"""
Prediction utilities for Alzheimer's disease detection.
"""

import numpy as np
import pandas as pd


class PredictionService:
    """Service for making predictions on new data."""
    
    def __init__(self, model, scaler=None, feature_names=None):
        """
        Initialize prediction service.
        
        Parameters
        ----------
        model : AlzheimersDetectionModel
            Trained model
        scaler : StandardScaler, optional
            Fitted scaler for feature scaling
        feature_names : list, optional
            Names of features used in training
        """
        self.model = model
        self.scaler = scaler
        self.feature_names = feature_names
    
    def predict_single(self, features_dict):
        """
        Make prediction for a single sample.
        
        Parameters
        ----------
        features_dict : dict
            Dictionary with feature names as keys and values
            
        Returns
        -------
        tuple
            (predicted_label, confidence_score)
        """
        # Convert to dataframe for validation
        df = pd.DataFrame([features_dict])
        
        # Validate features
        if self.feature_names:
            missing_features = set(self.feature_names) - set(df.columns)
            if missing_features:
                raise ValueError(f"Missing features: {missing_features}")
            df = df[self.feature_names]
        
        # Scale if scaler is provided
        if self.scaler:
            features = self.scaler.transform(df.values)
        else:
            features = df.values
        
        # Make prediction
        prediction = self.model.predict(features)[0]
        proba = self.model.predict_proba(features)[0]
        confidence = np.max(proba)
        
        return prediction, confidence
    
    def predict_batch(self, features_array):
        """
        Make predictions for multiple samples.
        
        Parameters
        ----------
        features_array : np.ndarray or pd.DataFrame
            Array or dataframe with feature data
            
        Returns
        -------
        tuple
            (predictions, confidences)
        """
        # Scale if scaler is provided
        if self.scaler:
            features = self.scaler.transform(features_array)
        else:
            features = features_array
        
        # Make predictions
        predictions = self.model.predict(features)
        probas = self.model.predict_proba(features)
        confidences = np.max(probas, axis=1)
        
        return predictions, confidences
    
    def predict_with_risk_level(self, features_dict):
        """
        Make prediction with risk level classification.
        
        Parameters
        ----------
        features_dict : dict
            Dictionary with feature names as keys and values
            
        Returns
        -------
        dict
            Dictionary with prediction, confidence, and risk level
        """
        prediction, confidence = self.predict_single(features_dict)
        
        # Classify risk level based on confidence
        if confidence >= 0.8:
            risk_level = 'HIGH'
        elif confidence >= 0.6:
            risk_level = 'MEDIUM'
        else:
            risk_level = 'LOW'
        
        return {
            'prediction': prediction,
            'confidence': confidence,
            'risk_level': risk_level
        }


def get_prediction_explanation(prediction, feature_names, feature_values, top_features_idx):
    """
    Generate explanation for prediction.
    
    Parameters
    ----------
    prediction : int
        Predicted class
    feature_names : list
        Names of features
    feature_values : np.ndarray
        Actual feature values
    top_features_idx : np.ndarray
        Indices of most important features
        
    Returns
    -------
    str
        Explanation text
    """
    explanation = f"Prediction: {'Alzheimer\'s Positive' if prediction == 1 else 'Alzheimer\'s Negative'}\n\n"
    explanation += "Top Contributing Features:\n"
    
    for idx in top_features_idx[-5:]:  # Top 5 features
        feature_name = feature_names[idx]
        feature_value = feature_values[idx]
        explanation += f"  - {feature_name}: {feature_value:.3f}\n"
    
    return explanation
