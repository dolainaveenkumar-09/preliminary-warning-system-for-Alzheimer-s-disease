"""
Data preprocessing and feature engineering module for Alzheimer's disease detection.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split


def load_data(filepath):
    """
    Load data from CSV file.
    
    Parameters
    ----------
    filepath : str
        Path to the CSV file
        
    Returns
    -------
    pd.DataFrame
        Loaded dataset
    """
    return pd.read_csv(filepath)


def handle_missing_values(df, strategy='mean'):
    """
    Handle missing values in the dataset.
    
    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe
    strategy : str
        Strategy for handling missing values ('mean', 'median', 'drop')
        
    Returns
    -------
    pd.DataFrame
        Dataframe with missing values handled
    """
    df_processed = df.copy()
    
    if strategy == 'drop':
        df_processed = df_processed.dropna()
    elif strategy == 'mean':
        numeric_cols = df_processed.select_dtypes(include=[np.number]).columns
        df_processed[numeric_cols] = df_processed[numeric_cols].fillna(
            df_processed[numeric_cols].mean()
        )
    elif strategy == 'median':
        numeric_cols = df_processed.select_dtypes(include=[np.number]).columns
        df_processed[numeric_cols] = df_processed[numeric_cols].fillna(
            df_processed[numeric_cols].median()
        )
    
    return df_processed


def encode_categorical_features(df, categorical_cols=None):
    """
    Encode categorical features using LabelEncoder.
    
    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe
    categorical_cols : list, optional
        List of categorical column names. If None, detects automatically.
        
    Returns
    -------
    tuple
        (processed dataframe, dictionary of encoders)
    """
    df_processed = df.copy()
    encoders = {}
    
    if categorical_cols is None:
        categorical_cols = df_processed.select_dtypes(include=['object']).columns
    
    for col in categorical_cols:
        if col in df_processed.columns:
            le = LabelEncoder()
            df_processed[col] = le.fit_transform(df_processed[col].astype(str))
            encoders[col] = le
    
    return df_processed, encoders


def feature_scaling(X_train, X_test=None):
    """
    Scale features using StandardScaler.
    
    Parameters
    ----------
    X_train : pd.DataFrame or np.ndarray
        Training features
    X_test : pd.DataFrame or np.ndarray, optional
        Testing features
        
    Returns
    -------
    tuple
        (scaled X_train, scaled X_test or None, scaler)
    """
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    
    if X_test is not None:
        X_test_scaled = scaler.transform(X_test)
        return X_train_scaled, X_test_scaled, scaler
    
    return X_train_scaled, None, scaler


def prepare_data(df, target_col, test_size=0.2, random_state=42, scale=True):
    """
    Prepare data for model training.
    
    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe
    target_col : str
        Name of target column
    test_size : float
        Fraction of data to use for testing
    random_state : int
        Random seed for reproducibility
    scale : bool
        Whether to scale features
        
    Returns
    -------
    tuple
        (X_train, X_test, y_train, y_test, scaler)
    """
    # Separate features and target
    X = df.drop(columns=[target_col])
    y = df[target_col]
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    
    # Scale features if requested
    scaler = None
    if scale:
        X_train, X_test, scaler = feature_scaling(X_train, X_test)
    
    return X_train, X_test, y_train, y_test, scaler


def get_feature_names(df, target_col):
    """
    Get feature names from dataframe.
    
    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe
    target_col : str
        Name of target column
        
    Returns
    -------
    list
        List of feature names
    """
    return df.drop(columns=[target_col]).columns.tolist()
