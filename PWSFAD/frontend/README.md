# Frontend Resources

This directory contains the Streamlit web frontend for the Alzheimer's Disease Detection system.

## Files

- **app.py** - Main Streamlit application
- **utils.py** - Utility functions for the frontend
- **.streamlit/config.toml** - Streamlit configuration

## Quick Start

### 1. Install Dependencies

```bash
pip install -r ../requirements.txt
```

### 2. Run the Application

```bash
streamlit run app.py
```

The application will open at `http://localhost:8501`

## Features

### 1. Patient Information
- Patient ID and Name
- Age and demographic data
- Date/time tracking

### 2. Medical Assessment
- MMSE (Mini-Mental State Examination) score
- MoCA (Montreal Cognitive Assessment) score
- FAQ (Functional Activities Questionnaire) score
- ADL and IADL scores
- Memory complaints assessment
- Behavioral problems tracking

### 3. Medical History
- Hypertension
- Diabetes
- Heart disease
- Stroke history
- Depression
- Sleep issues
- Head injury history
- Family history of Alzheimer's
- Alcohol use

### 4. Lifestyle Factors
- Physical activity level
- Cognitive activity level
- Social engagement
- Sleep quality
- Diet quality
- Stress level

### 5. Prediction Results
- Binary classification (Positive/Negative)
- Confidence score
- Risk level assessment (HIGH/MEDIUM/LOW)
- Interpretation and recommendations

### 6. Prediction History
- Track all predictions made
- View patient trends
- Export history as CSV

## How to Use

1. **Start the Application**
   ```bash
   streamlit run app.py
   ```

2. **Enter Patient Information**
   - Navigate to "Make Prediction" page
   - Fill in patient demographics on the "Patient Info" tab

3. **Complete Medical Assessment**
   - Enter cognitive test scores
   - Select relevant medical history items
   - Input lifestyle factors

4. **Review and Predict**
   - Review all entered information
   - Click "Generate Prediction" button

5. **View Results**
   - See prediction result and confidence score
   - Read interpretation and recommendations
   - Save or export results

6. **Check History**
   - Navigate to "View History" page
   - See all previous predictions
   - Download history as CSV

## Important Notes

⚠️ **DISCLAIMER**

This application is for **educational and research purposes only**.

- Predictions are AI-generated and should NOT be used for clinical diagnosis
- This tool is not a substitute for professional medical evaluation
- Always consult with qualified healthcare professionals
- Medical decisions must be made by licensed healthcare providers

## System Requirements

- Python 3.8 or higher
- 4GB RAM minimum
- Modern web browser
- Internet connection for Streamlit

## Troubleshooting

### Models/Scaler Not Found
If you see an error about missing models:
1. Make sure you've run the training notebook first
2. Training notebook: `../notebooks/02_model_training.ipynb`
3. Models should be saved in `../models/` directory

### Port Already in Use
If port 8501 is already in use:
```bash
streamlit run app.py --server.port 8502
```

### Performance Issues
- Close other applications
- Clear browser cache
- Restart the Streamlit app

## Advanced Usage

### Running on Different Port
```bash
streamlit run app.py --server.port 8502
```

### Running on Public URL
```bash
streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```

### Running with Different Configuration
Edit `.streamlit/config.toml` to customize:
- Theme colors
- Font
- Logger level
- Client settings

## Features Coming Soon

- Patient data export to PDF
- Integration with EHR systems
- Multi-language support
- Advanced analytics and reporting
- Batch prediction processing
- User authentication
- Data encryption

## Support

For issues or questions:
1. Check the application's "About" page
2. Review the main README.md
3. Check server logs for error messages

---

**Last Updated:** April 13, 2026
