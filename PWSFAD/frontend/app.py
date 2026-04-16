"""
Streamlit application for Alzheimer's Disease Detection
This application provides a user-friendly interface for predicting Alzheimer's disease risk.
"""

import os
import sys
import streamlit as st
import pandas as pd
import numpy as np
import pickle
import joblib
from datetime import datetime

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.models import AlzheimersDetectionModel
from src.predict import PredictionService
from src.preprocessing import get_feature_names, load_data

# Configuration
st.set_page_config(
    page_title="Alzheimer's Disease Detection",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding-top: 2rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 5px;
    }
    .prediction-high {
        background-color: #ffcccc;
        padding: 20px;
        border-radius: 5px;
        border-left: 5px solid #ff0000;
    }
    .prediction-medium {
        background-color: #ffffcc;
        padding: 20px;
        border-radius: 5px;
        border-left: 5px solid #ffaa00;
    }
    .prediction-low {
        background-color: #ccffcc;
        padding: 20px;
        border-radius: 5px;
        border-left: 5px solid #00aa00;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_model_and_scaler():
    """Load pre-trained model and scaler."""
    try:
        model = AlzheimersDetectionModel()
        model.load_model('../models/best_model.pkl')
        scaler = joblib.load('../models/scaler.pkl')
        
        # Load feature names from data
        df = load_data('../data/alzheimers_disease_data.csv')
        target_col = 'diagnosis' if 'diagnosis' in df.columns else df.columns[-1]
        feature_names = get_feature_names(df, target_col)
        
        return model, scaler, feature_names
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None, None, None


def get_patient_info():
    """Collect patient demographic information."""
    st.subheader("👤 Patient Information")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        patient_id = st.text_input("Patient ID", "P001")
    
    with col2:
        patient_name = st.text_input("Patient Name", "John Doe")
    
    with col3:
        age = st.number_input("Age", min_value=18, max_value=120, value=65)
    
    return {
        "patient_id": patient_id,
        "patient_name": patient_name,
        "age": age,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }


def get_medical_features():
    """Collect medical and cognitive test features."""
    st.subheader("🏥 Medical & Cognitive Features")
    
    col1, col2, col3 = st.columns(3)
    
    features = {}
    
    # Basic health metrics
    with col1:
        st.write("**Basic Health Metrics**")
        features['age'] = st.slider("Age", 18, 120, 65)
        features['mmse_score'] = st.slider("MMSE Score (0-30)", 0, 30, 24,
                                           help="Mini-Mental State Examination")
        features['moca_score'] = st.slider("MoCA Score (0-30)", 0, 30, 26,
                                          help="Montreal Cognitive Assessment")
    
    with col2:
        st.write("**Functional Assessment**")
        features['faq_score'] = st.slider("FAQ Score (0-30)", 0, 30, 6,
                                         help="Functional Activities Questionnaire")
        features['adl_score'] = st.slider("ADL Score (0-10)", 0, 10, 8,
                                         help="Activities of Daily Living")
        features['iadl_score'] = st.slider("IADL Score (0-8)", 0, 8, 7,
                                          help="Instrumental Activities of Daily Living")
    
    with col3:
        st.write("**Memory & Cognitive Tests**")
        features['memory_complaints'] = st.slider("Memory Complaints (0-10)", 0, 10, 2)
        features['behavioral_problems'] = st.slider("Behavioral Problems (0-10)", 0, 10, 1)
        features['apathy_score'] = st.slider("Apathy Score (0-10)", 0, 10, 2)
    
    return features


def get_medical_history():
    """Collect medical history."""
    st.subheader("📋 Medical History")
    
    col1, col2, col3 = st.columns(3)
    
    medical_hist = {}
    
    with col1:
        medical_hist['hypertension'] = st.checkbox("Hypertension")
        medical_hist['diabetes'] = st.checkbox("Diabetes")
        medical_hist['heart_disease'] = st.checkbox("Heart Disease")
    
    with col2:
        medical_hist['stroke_history'] = st.checkbox("History of Stroke")
        medical_hist['depression'] = st.checkbox("Depression")
        medical_hist['sleep_issues'] = st.checkbox("Sleep Issues")
    
    with col3:
        medical_hist['head_injury'] = st.checkbox("Head Injury History")
        medical_hist['family_history'] = st.checkbox("Family History of Alzheimer's")
        medical_hist['alcohol_use'] = st.checkbox("Significant Alcohol Use")
    
    return medical_hist


def get_lifestyle_factors():
    """Collect lifestyle factors."""
    st.subheader("🏃 Lifestyle Factors")
    
    col1, col2, col3 = st.columns(3)
    
    lifestyle = {}
    
    with col1:
        lifestyle['physical_activity'] = st.slider("Physical Activity Level (0-10)", 0, 10, 5)
        lifestyle['cognitive_activity'] = st.slider("Cognitive Activity Level (0-10)", 0, 10, 6)
    
    with col2:
        lifestyle['social_engagement'] = st.slider("Social Engagement Level (0-10)", 0, 10, 6)
        lifestyle['sleep_quality'] = st.slider("Sleep Quality (0-10)", 0, 10, 7)
    
    with col3:
        lifestyle['diet_quality'] = st.slider("Diet Quality (0-10)", 0, 10, 6)
        lifestyle['stress_level'] = st.slider("Stress Level (0-10)", 0, 10, 4)
    
    return lifestyle


def prepare_prediction_data(features_dict, model_features):
    """Prepare data for prediction."""
    # Create a dataframe with all required features
    prediction_data = {}
    
    for feature in model_features:
        if feature.lower() in [k.lower() for k in features_dict.keys()]:
            # Find the key with matching name (case-insensitive)
            matching_key = next((k for k in features_dict.keys() if k.lower() == feature.lower()), None)
            if matching_key:
                prediction_data[feature] = [features_dict[matching_key]]
        else:
            # Use default value for missing features
            prediction_data[feature] = [0]
    
    return pd.DataFrame(prediction_data)


def display_prediction_result(prediction, confidence, features_dict):
    """Display prediction results."""
    st.subheader("🎯 Prediction Result")
    
    # Determine risk level
    if confidence >= 0.8:
        risk_level = "HIGH RISK"
        css_class = "prediction-high"
        emoji = "⚠️"
    elif confidence >= 0.6:
        risk_level = "MEDIUM RISK"
        css_class = "prediction-medium"
        emoji = "⚠️"
    else:
        risk_level = "LOW RISK"
        css_class = "prediction-low"
        emoji = "✅"
    
    # Display prediction card
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Confidence Score", f"{confidence:.1%}")
    
    with col2:
        st.metric("Risk Level", risk_level)
    
    # Display detailed result
    prediction_label = "Positive for Alzheimer's" if prediction == 1 else "Negative for Alzheimer's"
    
    html_content = f"""
    <div style="background-color: {'#ffcccc' if prediction == 1 else '#ccffcc'}; 
                padding: 20px; border-radius: 5px; border-left: 5px solid {'#ff0000' if prediction == 1 else '#00aa00'};">
        <h3 style="margin: 0;">{emoji} {prediction_label}</h3>
        <p style="margin: 10px 0 0 0; color: #333;">
            Confidence: {confidence:.1%} | Risk Level: {risk_level}
        </p>
    </div>
    """
    st.markdown(html_content, unsafe_allow_html=True)
    
    # Add interpretation
    with st.expander("📖 Understanding the Result"):
        if prediction == 1:
            st.warning(
                """
                This prediction suggests a positive indication for Alzheimer's disease.
                **Please note:** This is an AI prediction and should NOT be used for clinical diagnosis.
                
                **Recommendations:**
                - Consult with a qualified neurologist or geriatrician for proper evaluation
                - Undergo comprehensive clinical testing and assessment
                - Request advanced imaging (MRI, PET scan) if recommended by healthcare provider
                - Discuss treatment options and management strategies with your doctor
                """
            )
        else:
            st.success(
                """
                This prediction suggests a negative indication for Alzheimer's disease.
                
                **Recommendations:**
                - Continue maintaining healthy lifestyle habits
                - Regular cognitive assessments and health check-ups
                - Stay physically and mentally active
                - Maintain social connections
                - Follow a balanced diet and get adequate sleep
                """
            )


def save_prediction_history(patient_info, features_dict, prediction, confidence):
    """Save prediction to history."""
    if 'prediction_history' not in st.session_state:
        st.session_state.prediction_history = []
    
    history_record = {
        "timestamp": patient_info["date"],
        "patient_id": patient_info["patient_id"],
        "patient_name": patient_info["patient_name"],
        "age": patient_info["age"],
        "prediction": "Positive" if prediction == 1 else "Negative",
        "confidence": f"{confidence:.1%}"
    }
    
    st.session_state.prediction_history.insert(0, history_record)


def display_prediction_history():
    """Display prediction history."""
    if 'prediction_history' in st.session_state and st.session_state.prediction_history:
        st.subheader("📊 Prediction History")
        
        history_df = pd.DataFrame(st.session_state.prediction_history)
        st.dataframe(history_df, use_container_width=True)
        
        # Download button
        csv = history_df.to_csv(index=False)
        st.download_button(
            label="📥 Download History as CSV",
            data=csv,
            file_name="prediction_history.csv",
            mime="text/csv"
        )


def main():
    """Main application."""
    st.title("🧠 Alzheimer's Disease Detection System")
    st.write("An AI-powered tool to assess Alzheimer's disease risk based on medical and cognitive features")
    
    # Load model
    model, scaler, feature_names = load_model_and_scaler()
    
    if model is None or scaler is None:
        st.error("Unable to load the trained model. Please ensure model files are in place.")
        st.info("Make sure to run the training notebook first (02_model_training.ipynb)")
        return
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        page = st.radio(
            "Select Page:",
            ["🏥 Make Prediction", "📊 View History", "ℹ️ About"]
        )
    
    # Main content
    if page == "🏥 Make Prediction":
        # Create tabs for different sections
        patient_tab, medical_tab, lifestyle_tab, review_tab = st.tabs(
            ["Patient Info", "Medical Assessment", "Lifestyle", "Review & Predict"]
        )
        
        with patient_tab:
            patient_info = get_patient_info()
        
        with medical_tab:
            medical_features = get_medical_features()
            medical_history = get_medical_history()
        
        with lifestyle_tab:
            lifestyle_factors = get_lifestyle_factors()
        
        with review_tab:
            st.subheader("📋 Review Information Before Prediction")
            
            # Combine all data
            all_features = {**medical_features, **medical_history, **lifestyle_factors}
            
            # Display summary
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Patient Information**")
                st.write(f"- Name: {patient_info['patient_name']}")
                st.write(f"- ID: {patient_info['patient_id']}")
                st.write(f"- Age: {patient_info['age']} years")
            
            with col2:
                st.write("**Key Scores**")
                st.write(f"- MMSE Score: {medical_features.get('mmse_score', 'N/A')}")
                st.write(f"- MoCA Score: {medical_features.get('moca_score', 'N/A')}")
                st.write(f"- FAQ Score: {medical_features.get('faq_score', 'N/A')}")
            
            # Medical history summary
            st.write("**Medical History**")
            conditions = [k.replace('_', ' ').title() for k, v in medical_history.items() if v]
            if conditions:
                st.write(", ".join(conditions))
            else:
                st.write("No significant conditions reported")
            
            # Prediction button
            if st.button("🔮 Generate Prediction", use_container_width=True, type="primary"):
                try:
                    # Initialize prediction service
                    predictor = PredictionService(model, scaler=scaler, feature_names=feature_names)
                    
                    # Make prediction
                    prediction_data = prepare_prediction_data(all_features, feature_names)
                    
                    # Handle prediction
                    predictions, confidences = predictor.predict_batch(scaler.transform(prediction_data.values))
                    
                    prediction = predictions[0]
                    confidence = confidences[0]
                    
                    # Save to history
                    save_prediction_history(patient_info, all_features, prediction, confidence)
                    
                    # Display results
                    st.divider()
                    display_prediction_result(prediction, confidence, all_features)
                    
                    st.success("✅ Prediction completed successfully!")
                    
                except Exception as e:
                    st.error(f"❌ Error making prediction: {str(e)}")
                    st.info("Please ensure all required data is properly entered.")
    
    elif page == "📊 View History":
        st.header("📊 Prediction History")
        display_prediction_history()
        
        if not st.session_state.get('prediction_history'):
            st.info("No prediction history yet. Go to 'Make Prediction' to create one.")
    
    elif page == "ℹ️ About":
        st.header("ℹ️ About This Application")
        
        st.write(
            """
            ## Alzheimer's Disease Detection System
            
            This application uses machine learning to assess the risk of Alzheimer's disease
            based on cognitive and medical assessments.
            
            ### Features
            - **Patient Information Management**: Track patient demographics
            - **Cognitive Assessment**: MMSE, MoCA, and other cognitive tests
            - **Medical History**: Record relevant medical conditions
            - **Lifestyle Factors**: Consider lifestyle and daily activities
            - **Risk Prediction**: AI-powered risk assessment
            - **Prediction History**: Track predictions over time
            
            ### Important Disclaimer
            ⚠️ **This application is for educational and research purposes only.**
            
            - Predictions should NOT be used for clinical diagnosis
            - Always consult with qualified healthcare professionals
            - This tool complements, but does not replace, clinical evaluation
            - Medical decisions should only be made by licensed healthcare providers
            
            ### How to Use
            1. Enter patient information
            2. Complete medical and cognitive assessments
            3. Review lifestyle factors
            4. Generate prediction
            5. Discuss results with healthcare provider
            
            ### Model Information
            - **Algorithm**: Ensemble of multiple ML models
            - **Training Data**: Comprehensive Alzheimer's disease dataset
            - **Validation**: Cross-validated with high accuracy
            """
        )
        
        with st.expander("📚 References"):
            st.write(
                """
                - Folstein, M. F., Folstein, S. E., & McHugh, P. R. (1975). 
                  "Mini-mental state". Journal of Psychiatric Research, 12(3), 189-198.
                
                - Nasreddine, Z. S., et al. (2005). 
                  "The Montreal Cognitive Assessment (MoCA): A Brief Screening Tool for Mild Cognitive Impairment". 
                  Journal of the American Geriatrics Society, 53(4), 695-699.
                
                - Pfeffer, R. I., et al. (1982). 
                  "Measurement of Functional Activities in Older Adults in the Home". 
                  Journal of the American Geriatrics Society, 30(1), 51-57.
                """
            )


if __name__ == "__main__":
    main()
