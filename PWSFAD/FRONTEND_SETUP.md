# Frontend Setup and Usage Guide

This guide covers how to set up and run the Alzheimer's Disease Detection frontend application.

## Overview

The project includes two frontend options:

1. **Streamlit Web App** (Recommended for ease of use)
2. **Flask REST API + HTML/CSS/JS Web Interface** (For more advanced deployments)

## Prerequisites

- Python 3.8+
- All dependencies from `requirements.txt` installed
- Trained model files in the `..\models\` directory
- Dataset in `..\data\` directory

## Option 1: Streamlit Application (Recommended)

### Setup

1. **Install dependencies** (if not already installed):
```bash
pip install -r ../requirements.txt
```

2. **Verify model files exist**:
   - `../models/best_model.pkl`
   - `../models/scaler.pkl`
   - `../data/alzheimers_disease_data.csv`

### Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your default browser at `http://localhost:8501`

### Features

- **Tabbed Interface**: Organized sections for patient info, medical assessment, and lifestyle factors
- **Real-time Input Validation**: Ensures all data is entered correctly
- **Interactive Prediction**: Generate predictions with a single click
- **Prediction History**: Track all predictions made in the current session
- **CSV Export**: Download prediction history for record keeping
- **Responsive Design**: Works on desktop and tablet devices

### Using the Streamlit App

1. Go to the **"Make Prediction"** page
2. Fill in patient information on the **"Patient Info"** tab
3. Complete medical assessment on the **"Medical Assessment"** tab
4. Enter lifestyle factors on the **"Lifestyle"** tab
5. Review information on the **"Review & Predict"** tab
6. Click **"Generate Prediction"** button
7. View results and interpretation
8. Access **"View History"** page to see all predictions

## Option 2: Flask REST API + Web Interface

### Setup

1. **Install dependencies** (if not already installed):
```bash
pip install -r ../requirements.txt
```

2. **Verify model files exist** in `../models/` and data in `../data/`

### Run the Backend API

From the `frontend/` directory:

```bash
python api.py
```

The API will start on `http://localhost:5000`

### Run the Web Frontend

In a new terminal window, from the `frontend/` directory:

```bash
# Using Python's built-in server
python -m http.server 8000
```

Then open your browser to `http://localhost:8000`

Alternatively, use any HTTP server:
```bash
# Using Node.js http-server (if installed)
npx http-server

# Using PHP (if available)
php -S localhost:8000
```

### API Endpoints

#### Health Check
```
GET /api/health
```

Response:
```json
{
    "status": "healthy",
    "timestamp": "2026-04-13T10:30:00",
    "model_loaded": true
}
```

#### Make Prediction
```
POST /api/predict
Content-Type: application/json

{
    "patient_name": "John Doe",
    "patient_id": "P001",
    "age": 65,
    "mmse_score": 24,
    "moca_score": 26,
    "faq_score": 6,
    "adl_score": 8,
    "iadl_score": 7,
    "memory_complaints": 2,
    "hypertension": 0,
    "diabetes": 0,
    "heart_disease": 0,
    "stroke_history": 0,
    "depression": 0,
    "family_history": 0
}
```

Response:
```json
{
    "success": true,
    "prediction": "Negative",
    "confidence": 0.85,
    "risk_level": "LOW",
    "message": "Prediction successful"
}
```

#### Get Prediction History
```
GET /api/history
```

Response:
```json
{
    "history": [...],
    "count": 10
}
```

#### Get Required Features
```
GET /api/features
```

Response:
```json
{
    "features": ["age", "mmse_score", "moca_score", ...],
    "count": 45
}
```

### Error Handling

All errors are returned with appropriate HTTP status codes:

- **400**: Bad Request (invalid input)
- **404**: Not Found (endpoint doesn't exist)
- **500**: Internal Server Error (model not loaded or processing error)

## Comparison: Streamlit vs Flask

| Feature | Streamlit | Flask |
|---------|-----------|-------|
| Setup Time | 5 minutes | 10-15 minutes |
| Learning Curve | Very easy | Moderate |
| Scalability | Good | Excellent |
| Mobile Support | Good | Excellent |
| Customization | Limited | Unlimited |
| Performance | Good | Excellent |
| Deployment | Simple | More complex |
| Authentication | Limited | Available |

## Troubleshooting

### Model/Scaler Not Found Error

**Solution:**
1. Verify model files exist in `../models/` directory
2. Run the training notebook first: `../notebooks/02_model_training.ipynb`
3. Check file paths in the application code

### Port Already in Use

**Solution for Streamlit:**
```bash
streamlit run app.py --server.port 8502
```

**Solution for Flask:**
```bash
# Change port in api.py before running
# Or use environment variable
set FLASK_PORT=5001
python api.py
```

### CORS Errors (Flask + Web)

The Flask API includes CORS support. If still experiencing issues:
1. Check browser console for detailed error messages
2. Verify API server is running: `http://localhost:5000/api/health`
3. Update CORS settings in `api.py` if needed

### Connection Refused Error

**Solution:**
1. Ensure the backend/Streamlit server is running
2. Check if the correct port is being used
3. Check firewall settings
4. Try `localhost` instead of `127.0.0.1` if issues persist

## Performance Tips

1. **Streamlit App**: Clear browser cache if experiencing slow loads
2. **Flask API**: Use `python -m gunicorn api:app` for production
3. Both: Close other applications to free up system resources

## Security Considerations

⚠️ **For Development Only**:
- Both applications run in development mode
- No authentication implemented
- No data encryption
- Use HTTPS in production

**For Production Deployment**:
- Use proper authentication (OAuth, JWT)
- Enable HTTPS/SSL
- Implement rate limiting
- Add data validation and sanitization
- Use environment variables for sensitive data
- Deploy with production WSGI server (Gunicorn, uWSGI)

## Deployment

### Streamlit Cloud Deployment
```bash
streamlit deployment through Streamlit Cloud
# Follow instructions at https://streamlit.io/cloud
```

### Flask Production Deployment
```bash
gunicorn -w 4 -b 0.0.0.0:5000 api:app
```

## Next Steps

1. **Data Privacy**: Implement proper data handling and storage
2. **Authentication**: Add user authentication system
3. **Database**: Add persistent storage for predictions
4. **Notifications**: Add email/SMS alerts for high-risk cases
5. **Analytics**: Track and analyze prediction trends
6. **Mobile App**: Create native mobile application

## Support

For issues or questions:
1. Check the application's built-in help (Streamlit: "About" page)
2. Review server logs for error messages
3. Consult main README.md for project information

---

**Last Updated:** April 13, 2026
