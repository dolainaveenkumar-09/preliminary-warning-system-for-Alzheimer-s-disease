"""
Utility functions for the Alzheimer's Disease Detection frontend.
"""

import streamlit as st
import pandas as pd
from datetime import datetime
import os


def initialize_session_state():
    """Initialize session state variables."""
    if 'prediction_history' not in st.session_state:
        st.session_state.prediction_history = []
    
    if 'current_patient' not in st.session_state:
        st.session_state.current_patient = {}


def export_prediction_report(patient_info, features, prediction, confidence):
    """Export prediction report as text."""
    report = f"""
    ========================================
    ALZHEIMER'S DISEASE DETECTION REPORT
    ========================================
    
    Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    
    PATIENT INFORMATION
    -------------------
    Name: {patient_info.get('patient_name', 'N/A')}
    ID: {patient_info.get('patient_id', 'N/A')}
    Age: {patient_info.get('age', 'N/A')} years
    
    PREDICTION RESULT
    ----------------
    Diagnosis: {'Positive for Alzheimer\'s' if prediction == 1 else 'Negative for Alzheimer\'s'}
    Confidence: {confidence:.1%}
    Risk Level: {'HIGH' if confidence >= 0.8 else 'MEDIUM' if confidence >= 0.6 else 'LOW'}
    
    ASSESSMENT FEATURES
    ------------------
    """
    
    for key, value in features.items():
        report += f"\n{key.replace('_', ' ').title()}: {value}"
    
    report += """
    
    DISCLAIMER
    ----------
    This prediction is AI-generated and should NOT be used for clinical diagnosis.
    Please consult with a qualified healthcare professional for proper evaluation.
    
    ========================================
    """
    
    return report


def get_risk_color(confidence):
    """Get color based on risk level."""
    if confidence >= 0.8:
        return "#ff0000"  # Red for HIGH
    elif confidence >= 0.6:
        return "#ffaa00"  # Orange for MEDIUM
    else:
        return "#00aa00"  # Green for LOW


def get_risk_level_text(confidence):
    """Get risk level text."""
    if confidence >= 0.8:
        return "🔴 HIGH RISK"
    elif confidence >= 0.6:
        return "🟠 MEDIUM RISK"
    else:
        return "🟢 LOW RISK"


def format_features_for_display(features_dict):
    """Format features dictionary for display."""
    formatted = {}
    for key, value in features_dict.items():
        display_key = key.replace('_', ' ').title()
        formatted[display_key] = value
    return formatted


def validate_feature_inputs(features_dict):
    """Validate that all required features are provided."""
    required_fields = ['age', 'mmse_score', 'moca_score', 'faq_score']
    
    missing_fields = [field for field in required_fields if field not in features_dict]
    
    if missing_fields:
        return False, f"Missing required fields: {', '.join(missing_fields)}"
    
    return True, "All required fields present"


def get_prediction_interpretation(prediction, confidence, age):
    """Get interpretation text based on prediction."""
    if prediction == 1:
        interpretation = f"""
        **Prediction: POSITIVE for Alzheimer's Disease**
        
        This assessment suggests characteristics consistent with Alzheimer's disease with 
        {confidence:.1%} confidence. However, this is an AI prediction and should be confirmed 
        with clinical evaluation.
        """
    else:
        interpretation = f"""
        **Prediction: NEGATIVE for Alzheimer's Disease**
        
        This assessment suggests characteristics not consistent with Alzheimer's disease.
        However, regular monitoring is recommended, especially given the patient's age of {age} years.
        """
    
    return interpretation
