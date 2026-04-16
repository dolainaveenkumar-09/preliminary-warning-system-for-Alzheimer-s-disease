# Alzheimer's Disease Detection ML Project

A machine learning project designed to detect Alzheimer's disease using classification models trained on health, demographic, and cognitive features.

## 📋 Project Overview

This project implements multiple classification algorithms to predict the likelihood of Alzheimer's disease based on patient health metrics and cognitive assessments. The project includes comprehensive data exploration, preprocessing, model training, evaluation, and prediction capabilities.

## 📁 Project Structure

```
.
├── .github/
│   └── copilot-instructions.md       # Copilot customization instructions
├── src/                               # Source code modules
│   ├── __init__.py                   # Package initialization
│   ├── preprocessing.py              # Data cleaning and feature engineering
│   ├── models.py                     # Model definitions and training
│   ├── evaluation.py                 # Evaluation metrics and visualization
│   └── predict.py                    # Prediction utilities
├── frontend/                          # Web application frontend
│   ├── app.py                        # Streamlit application
│   ├── api.py                        # Flask REST API (alternative)
│   ├── utils.py                      # Utility functions
│   ├── templates/                    # HTML templates
│   ├── static/                       # CSS and JavaScript files
│   ├── .streamlit/config.toml        # Streamlit configuration
│   └── README.md                     # Frontend documentation
├── notebooks/                         # Jupyter notebooks
│   ├── 01_exploratory_data_analysis.ipynb
│   ├── 02_model_training.ipynb
│   └── 03_model_evaluation.ipynb
├── data/                              # Dataset directory
├── models/                            # Saved trained models
├── results/                           # Results and visualizations
├── requirements.txt                   # Python dependencies
├── README.md                          # This file
├── FRONTEND_SETUP.md                 # Frontend setup guide
└── .gitignore                         # Git ignore file
```

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- pip or conda package manager

### Setup Instructions

1. **Create and activate a virtual environment:**

```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

2. **Install required packages:**

```bash
pip install -r requirements.txt
```

## � Quick Start

### 1. Run the Streamlit Frontend (Recommended)

```bash
cd frontend
streamlit run app.py
```

Visit `http://localhost:8501` in your browser.

### 2. Train Models (First Time Only)

```bash
jupyter notebook notebooks/02_model_training.ipynb
```

### 3. Explore Data

```bash
jupyter notebook notebooks/01_exploratory_data_analysis.ipynb
```

### 4. Evaluate Models

```bash
jupyter notebook notebooks/03_model_evaluation.ipynb
```

For detailed frontend setup instructions, see [FRONTEND_SETUP.md](FRONTEND_SETUP.md)

## 🎯 Web Interface

The project includes a user-friendly Streamlit web application for making predictions:

- **Patient Information Management** - Track demographics and medical history
- **Medical Assessment** - Input cognitive test scores (MMSE, MoCA, FAQ)
- **Lifestyle Factors** - Consider physical activity, diet, social engagement
- **Real-time Predictions** - Get instant risk assessment with confidence scores
- **Prediction History** - Track and export all predictions
- **Risk Levels** - HIGH/MEDIUM/LOW classification with recommendations

### Running the Frontend

```bash
cd frontend
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

### 📊 Key Features
- **Missing value handling** - Multiple strategies (mean, median, drop)
- **Categorical encoding** - Label encoding for categorical features
- **Feature scaling** - StandardScaler for numerical features
- **Data splitting** - Train-test split with stratification

### Machine Learning Models
- **Logistic Regression** - Fast baseline model
- **Random Forest** - Ensemble tree-based model
- **Gradient Boosting** - Advanced ensemble technique
- **Support Vector Machine** - Non-linear classifier
- **Model Ensemble** - Voting-based ensemble predictions

### Model Evaluation
- **Classification metrics** - Accuracy, Precision, Recall, F1-Score, AUC-ROC
- **Confusion Matrix** - Detailed prediction breakdown
- **ROC Curve** - Performance visualization
- **Cross-validation** - Robust model assessment
- **Feature Importance** - Identify key predictive features

### Prediction Service
- **Single prediction** - Predict for individual samples
- **Batch prediction** - Predict for multiple samples
- **Risk level classification** - HIGH/MEDIUM/LOW risk assessment
- **Confidence scoring** - Prediction confidence estimation

## 🚀 Quick Start

### 1. Explore Data
Start with the exploratory data analysis notebook:

```bash
jupyter notebook notebooks/01_exploratory_data_analysis.ipynb
```

### 2. Train Models
Use the model training notebook:

```bash
jupyter notebook notebooks/02_model_training.ipynb
```

### 3. Evaluate Models
Evaluate and compare model performance:

```bash
jupyter notebook notebooks/03_model_evaluation.ipynb
```

## 📝 Usage Examples

### Load and Preprocess Data

```python
from src.preprocessing import load_data, handle_missing_values, prepare_data

# Load data
df = load_data('data/dataset.csv')

# Handle missing values
df = handle_missing_values(df, strategy='mean')

# Prepare data for training
X_train, X_test, y_train, y_test, scaler = prepare_data(
    df, 
    target_col='diagnosis',
    test_size=0.2,
    scale=True
)
```

### Train Model

```python
from src.models import AlzheimersDetectionModel

# Create and train model
model = AlzheimersDetectionModel(model_type='random_forest')
model.train(X_train, y_train)

# Save model
model.save_model('models/random_forest_model.pkl')
```

### Evaluate Model

```python
from src.evaluation import ModelEvaluator

# Make predictions
y_pred = model.predict(X_test)
y_pred_proba = model.predict_proba(X_test)

# Evaluate
evaluator = ModelEvaluator(y_test, y_pred, y_pred_proba)
metrics = evaluator.calculate_metrics()
print(evaluator.get_classification_report())

# Visualize results
evaluator.plot_confusion_matrix('results/confusion_matrix.png')
evaluator.plot_roc_curve('results/roc_curve.png')
evaluator.plot_metrics_comparison('results/metrics.png')
```

### Make Predictions

```python
from src.predict import PredictionService

# Initialize prediction service
predictor = PredictionService(model, scaler=scaler, feature_names=feature_names)

# Single prediction
features = {
    'age': 65,
    'mmse_score': 24,
    'faq_score': 10,
    # ... other features
}
prediction, confidence = predictor.predict_single(features)
print(f"Prediction: {prediction}, Confidence: {confidence:.2%}")

# Prediction with risk level
result = predictor.predict_with_risk_level(features)
print(result)
```

## 📊 Models Performance

After training, model performance metrics will be saved to `results/` directory including:
- Confusion matrices
- ROC curves
- Accuracy and F1-score comparisons
- Feature importance plots

## 🔧 Technologies Used

- **pandas** - Data manipulation and analysis
- **NumPy** - Numerical computations
- **scikit-learn** - Machine learning algorithms
- **Jupyter** - Interactive notebooks
- **Matplotlib & Seaborn** - Data visualization
- **joblib** - Model serialization

## 📚 Resources

- [Scikit-learn Documentation](https://scikit-learn.org)
- [Pandas Documentation](https://pandas.pydata.org)
- [Jupyter Documentation](https://jupyter.org)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📄 License

This project is open source and available under the MIT License.

## ⚠️ Disclaimer

This project is for educational and research purposes only. The models and predictions should not be used for actual clinical diagnosis. Always consult with qualified healthcare professionals for medical decisions.

## 📞 Support

For questions, issues, or suggestions, please open an issue in the repository.

---

**Last Updated:** April 13, 2026
