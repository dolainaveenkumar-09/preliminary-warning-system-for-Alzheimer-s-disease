# Quick Start Guide

Get started with the Alzheimer's Disease Detection system in 5 minutes!

## Option A: Quick Run (Models Already Trained)

```bash
# Navigate to frontend directory
cd frontend

# Run Streamlit app
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

## Option B: Complete Setup (First Time)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Train Models
```bash
jupyter notebook notebooks/02_model_training.ipynb
# Run all cells in the notebook
```

### Step 3: Run Frontend
```bash
cd frontend
streamlit run app.py
```

### Step 4: Make Predictions
1. Enter patient information
2. Fill in medical assessment scores
3. Click "Generate Prediction"
4. Review results and history

## System Requirements

- Python 3.8+
- 4GB RAM
- Modern web browser
- Models trained and saved in `/models` directory

## Directory Structure

```
New folder (3)/
├── frontend/           # ← Web application (START HERE)
│   └── app.py
├── notebooks/          # ← Training & analysis
│   └── 02_model_training.ipynb
├── data/               # ← Dataset location
├── models/             # ← Trained models (created during training)
└── requirements.txt    # ← Dependencies
```

## Common Commands

```bash
# Run Streamlit app
cd frontend && streamlit run app.py

# Run Jupyter notebook
jupyter notebook notebooks/02_model_training.ipynb

# Run Flask API (alternative)
cd frontend && python api.py

# View available features
python -c "from src.preprocessing import load_data, get_feature_names; df = load_data('data/alzheimers_disease_data.csv'); print(get_feature_names(df, 'diagnosis'))"
```

## Troubleshooting

### "Model file not found" Error
**Solution:** Ensure model training has been completed first
```bash
jupyter notebook notebooks/02_model_training.ipynb
```

### Port 8501 already in use
**Solution:** Use a different port
```bash
streamlit run app.py --server.port 8502
```

### Data file not found
**Solution:** Ensure CSV file is in `/data` directory with correct name

## Next Steps

1. ✅ **Run the app** - `cd frontend && streamlit run app.py`
2. 📊 **Explore data** - Check `notebooks/01_exploratory_data_analysis.ipynb`
3. 📈 **Evaluate models** - Check `notebooks/03_model_evaluation.ipynb`
4. 🚀 **Deploy** - See `FRONTEND_SETUP.md` for deployment options

## Features at a Glance

- 🧠 **AI-Powered Predictions** - Machine learning-based risk assessment
- 📋 **Patient Management** - Track patient information and history
- 📊 **Test Scoring** - Input MMSE, MoCA, FAQ and other assessments
- 📈 **Risk Classification** - HIGH/MEDIUM/LOW risk levels
- 💾 **History Tracking** - Save and export predictions
- 📱 **User-Friendly Interface** - Clean, intuitive web application

## Important ⚠️

This system is for **educational and research purposes only**. Always consult qualified healthcare professionals for medical decisions.

---

**Need help?** Check [FRONTEND_SETUP.md](FRONTEND_SETUP.md) for detailed documentation.
