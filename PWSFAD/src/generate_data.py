"""
Synthetic data generation for Alzheimer's disease detection project.
"""

import pandas as pd
import numpy as np
from sklearn.datasets import make_classification
import warnings
warnings.filterwarnings('ignore')

def generate_alzheimers_data(n_samples=5000, random_state=42):
    """
    Generate synthetic Alzheimer's disease dataset.

    Parameters
    ----------
    n_samples : int
        Number of samples to generate
    random_state : int
        Random seed for reproducibility

    Returns
    -------
    pd.DataFrame
        Synthetic dataset
    """

    np.random.seed(random_state)

    # Demographic features
    age = np.random.normal(75, 10, n_samples).clip(50, 100)
    gender = np.random.choice([0, 1], n_samples, p=[0.6, 0.4])  # 0=Female, 1=Male
    education_years = np.random.normal(12, 3, n_samples).clip(0, 20)

    # Lifestyle factors
    bmi = np.random.normal(27, 4, n_samples).clip(18, 40)
    smoking = np.random.choice([0, 1], n_samples, p=[0.7, 0.3])  # 0=No, 1=Yes
    alcohol_consumption = np.random.choice([0, 1, 2], n_samples, p=[0.4, 0.4, 0.2])  # 0=None, 1=Moderate, 2=Heavy
    physical_activity = np.random.choice([0, 1, 2], n_samples, p=[0.3, 0.5, 0.2])  # 0=Low, 1=Moderate, 2=High

    # Medical history
    family_history = np.random.choice([0, 1], n_samples, p=[0.8, 0.2])
    diabetes = np.random.choice([0, 1], n_samples, p=[0.75, 0.25])
    hypertension = np.random.choice([0, 1], n_samples, p=[0.6, 0.4])
    heart_disease = np.random.choice([0, 1], n_samples, p=[0.85, 0.15])
    stroke_history = np.random.choice([0, 1], n_samples, p=[0.9, 0.1])

    # Cognitive assessments (MMSE and MoCA scores)
    # Alzheimer's patients typically have lower scores
    mmse_score = np.random.normal(25, 5, n_samples).clip(0, 30)
    moca_score = np.random.normal(23, 6, n_samples).clip(0, 30)

    # Blood markers
    cholesterol_total = np.random.normal(200, 40, n_samples).clip(100, 350)
    glucose_level = np.random.normal(110, 30, n_samples).clip(70, 200)
    vitamin_d = np.random.normal(30, 15, n_samples).clip(5, 80)

    # Genetic factors (simplified)
    apoe_e4 = np.random.choice([0, 1], n_samples, p=[0.7, 0.3])  # APOE ε4 allele

    # Create features array for classification
    X_features = np.column_stack([
        age, gender, education_years, bmi, smoking, alcohol_consumption,
        physical_activity, family_history, diabetes, hypertension,
        heart_disease, stroke_history, mmse_score, moca_score,
        cholesterol_total, glucose_level, vitamin_d, apoe_e4
    ])

    # Generate target variable (Alzheimer's diagnosis)
    # Use make_classification to create realistic relationships
    X_synth, y_synth = make_classification(
        n_samples=n_samples,
        n_features=18,
        n_informative=10,
        n_redundant=5,
        n_clusters_per_class=1,
        weights=[0.7, 0.3],  # 70% healthy, 30% Alzheimer's
        flip_y=0.05,  # Add some noise
        random_state=random_state
    )

    # Adjust cognitive scores based on diagnosis
    alzheimers_mask = y_synth == 1
    mmse_score[alzheimers_mask] = np.random.normal(18, 4, alzheimers_mask.sum()).clip(0, 30)
    moca_score[alzheimers_mask] = np.random.normal(15, 5, alzheimers_mask.sum()).clip(0, 30)

    # Create DataFrame
    data = {
        'PatientID': range(1, n_samples + 1),
        'Age': age.astype(int),
        'Gender': gender,  # 0=Female, 1=Male
        'EducationLevel': education_years.astype(int),
        'BMI': np.round(bmi, 1),
        'Smoking': smoking,
        'AlcoholConsumption': alcohol_consumption,
        'PhysicalActivity': physical_activity,
        'FamilyHistoryAlzheimers': family_history,
        'Diabetes': diabetes,
        'Hypertension': hypertension,
        'HeartDisease': heart_disease,
        'StrokeHistory': stroke_history,
        'MMSE': mmse_score.astype(int),
        'MOCA': moca_score.astype(int),
        'CholesterolTotal': cholesterol_total.astype(int),
        'GlucoseLevel': glucose_level.astype(int),
        'VitaminD': np.round(vitamin_d, 1),
        'APOE_ε4': apoe_e4,
        'Diagnosis': y_synth  # 0=Healthy, 1=Alzheimer's
    }

    df = pd.DataFrame(data)

    # Add some functional assessment scores
    faq_score = np.random.normal(5, 3, n_samples).clip(0, 15)
    faq_score[alzheimers_mask] = np.random.normal(10, 3, alzheimers_mask.sum()).clip(0, 15)
    df['FAQ'] = faq_score.astype(int)

    return df

if __name__ == "__main__":
    # Generate dataset
    print("Generating synthetic Alzheimer's disease dataset...")
    df = generate_alzheimers_data(n_samples=5000)

    # Save to CSV
    output_path = "../data/alzheimers_disease_data.csv"
    df.to_csv(output_path, index=False)

    print(f"Dataset saved to {output_path}")
    print(f"Dataset shape: {df.shape}")
    print(f"\nDiagnosis distribution:")
    print(df['Diagnosis'].value_counts(normalize=True))
    print(f"\nSample of the data:")
    print(df.head())