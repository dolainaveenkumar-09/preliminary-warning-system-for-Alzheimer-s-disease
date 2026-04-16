"""
Flask API Backend for Alzheimer's Disease Detection
Provides REST API endpoints for predictions.
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import sys
import os
import joblib
import numpy as np
from datetime import datetime

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.models import AlzheimersDetectionModel
from src.predict import PredictionService
from src.preprocessing import load_data, get_feature_names

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Global variables for model and scaler
model = None
scaler = None
feature_names = None
prediction_history = []


def load_models():
    """Load pre-trained models and scaler."""
    global model, scaler, feature_names
    
    try:
        # Load model
        model = AlzheimersDetectionModel()
        model.load_model('models/best_model.pkl')
        
        # Load scaler
        scaler = joblib.load('models/scaler.pkl')
        
        # Load feature names
        df = load_data('data/alzheimers_disease_data.csv')
        target_col = 'diagnosis' if 'diagnosis' in df.columns else df.columns[-1]
        feature_names = get_feature_names(df, target_col)
        
        return True
    except Exception as e:
        print(f"Error loading models: {e}")
        return False


@app.route('/')
def index():
    """Serve the main page."""
    return render_template('index.html')


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'model_loaded': model is not None
    })


@app.route('/api/predict', methods=['POST'])
def predict():
    """Make a prediction based on patient data."""
    if model is None or scaler is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    try:
        data = request.get_json()
        
        # Extract features
        features = {}
        for fname in feature_names:
            if fname in data:
                features[fname] = data[fname]
            else:
                features[fname] = 0
        
        # Create prediction service
        predictor = PredictionService(model, scaler=scaler, feature_names=feature_names)
        
        # Prepare data for prediction
        feature_values = np.array([features[fname] for fname in feature_names]).reshape(1, -1)
        
        # Scale features
        scaled_features = scaler.transform(feature_values)
        
        # Make prediction
        predictions, confidences = predictor.predict_batch(scaled_features)
        
        prediction = int(predictions[0])
        confidence = float(confidences[0])
        
        # Determine risk level
        if confidence >= 0.8:
            risk_level = "HIGH"
        elif confidence >= 0.6:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"
        
        # Store in history
        history_record = {
            'timestamp': datetime.now().isoformat(),
            'patient_name': data.get('patient_name', 'Unknown'),
            'patient_id': data.get('patient_id', 'Unknown'),
            'prediction': 'Positive' if prediction == 1 else 'Negative',
            'confidence': f"{confidence:.1%}",
            'risk_level': risk_level
        }
        prediction_history.append(history_record)
        
        return jsonify({
            'success': True,
            'prediction': 'Positive' if prediction == 1 else 'Negative',
            'confidence': confidence,
            'risk_level': risk_level,
            'message': 'Prediction successful'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/history', methods=['GET'])
def get_history():
    """Get prediction history."""
    return jsonify({
        'history': prediction_history,
        'count': len(prediction_history)
    })


@app.route('/api/features', methods=['GET'])
def get_features():
    """Get list of required features."""
    if feature_names is None:
        return jsonify({'error': 'Features not loaded'}), 500
    
    return jsonify({
        'features': feature_names,
        'count': len(feature_names)
    })


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Load models
    if load_models():
        print("Models loaded successfully!")
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("Failed to load models!")
        sys.exit(1)
