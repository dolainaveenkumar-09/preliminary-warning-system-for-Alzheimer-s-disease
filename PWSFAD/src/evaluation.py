"""
Evaluation metrics and visualization utilities.
"""

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report, roc_curve, auc,
    roc_auc_score
)


class ModelEvaluator:
    """Evaluate model performance."""
    
    def __init__(self, y_true, y_pred, y_pred_proba=None):
        """
        Initialize evaluator.
        
        Parameters
        ----------
        y_true : np.ndarray
            True labels
        y_pred : np.ndarray
            Predicted labels
        y_pred_proba : np.ndarray, optional
            Prediction probabilities
        """
        self.y_true = y_true
        self.y_pred = y_pred
        self.y_pred_proba = y_pred_proba
        self.metrics = {}
    
    def calculate_metrics(self):
        """Calculate evaluation metrics."""
        self.metrics = {
            'accuracy': accuracy_score(self.y_true, self.y_pred),
            'precision': precision_score(self.y_true, self.y_pred, average='weighted', zero_division=0),
            'recall': recall_score(self.y_true, self.y_pred, average='weighted', zero_division=0),
            'f1': f1_score(self.y_true, self.y_pred, average='weighted', zero_division=0)
        }
        
        if self.y_pred_proba is not None and self.y_pred_proba.shape[1] == 2:
            self.metrics['auc'] = roc_auc_score(self.y_true, self.y_pred_proba[:, 1])
        
        return self.metrics
    
    def get_classification_report(self):
        """Get detailed classification report."""
        return classification_report(self.y_true, self.y_pred)
    
    def get_confusion_matrix(self):
        """Get confusion matrix."""
        return confusion_matrix(self.y_true, self.y_pred)
    
    def plot_confusion_matrix(self, save_path=None):
        """
        Plot confusion matrix.
        
        Parameters
        ----------
        save_path : str, optional
            Path to save the plot
        """
        cm = self.get_confusion_matrix()
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=True)
        plt.xlabel('Predicted')
        plt.ylabel('True')
        plt.title('Confusion Matrix')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_roc_curve(self, save_path=None):
        """
        Plot ROC curve.
        
        Parameters
        ----------
        save_path : str, optional
            Path to save the plot
        """
        if self.y_pred_proba is None or self.y_pred_proba.shape[1] != 2:
            print("ROC curve requires binary classification and prediction probabilities")
            return
        
        fpr, tpr, _ = roc_curve(self.y_true, self.y_pred_proba[:, 1])
        roc_auc = auc(fpr, tpr)
        
        plt.figure(figsize=(8, 6))
        plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC curve (AUC = {roc_auc:.2f})')
        plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', label='Random Classifier')
        plt.xlim([0.0, 1.0])
        plt.ylim([0.0, 1.05])
        plt.xlabel('False Positive Rate')
        plt.ylabel('True Positive Rate')
        plt.title('ROC Curve')
        plt.legend(loc="lower right")
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_metrics_comparison(self, save_path=None):
        """
        Plot metrics comparison.
        
        Parameters
        ----------
        save_path : str, optional
            Path to save the plot
        """
        if not self.metrics:
            self.calculate_metrics()
        
        metrics_names = list(self.metrics.keys())
        metrics_values = list(self.metrics.values())
        
        plt.figure(figsize=(10, 6))
        bars = plt.bar(metrics_names, metrics_values, color='steelblue')
        plt.ylabel('Score')
        plt.title('Model Performance Metrics')
        plt.ylim([0, 1])
        
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.3f}', ha='center', va='bottom')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_feature_importance(self, feature_names, importances, save_path=None, top_n=15):
        """
        Plot feature importance.
        
        Parameters
        ----------
        feature_names : list
            Names of features
        importances : np.ndarray
            Feature importance scores
        save_path : str, optional
            Path to save the plot
        top_n : int
            Number of top features to display
        """
        indices = np.argsort(importances)[-top_n:]
        
        plt.figure(figsize=(10, 8))
        plt.barh(range(len(indices)), importances[indices], color='steelblue')
        plt.yticks(range(len(indices)), [feature_names[i] for i in indices])
        plt.xlabel('Feature Importance')
        plt.title(f'Top {top_n} Feature Importance')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
