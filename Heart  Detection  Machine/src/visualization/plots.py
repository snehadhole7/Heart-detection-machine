"""
Visualization module
"""
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class Visualizer:
    """Visualization class"""
    
    def __init__(self, figsize=(12, 8), style='seaborn-v0_8-darkgrid'):
        """
        Initialize visualizer
        
        Args:
            figsize: Figure size
            style: Plot style
        """
        self.figsize = figsize
        self.style = style
        sns.set_style(style)
    
    def plot_distribution(self, data, column, bins=50, title=None):
        """
        Plot distribution of a column
        
        Args:
            data: Input data
            column: Column name
            bins: Number of bins
            title: Plot title
        """
        try:
            plt.figure(figsize=self.figsize)
            plt.hist(data[column], bins=bins, edgecolor='black')
            plt.xlabel(column)
            plt.ylabel('Frequency')
            plt.title(title or f'Distribution of {column}')
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            return plt.gcf()
        except Exception as e:
            logger.error(f"Error plotting distribution: {e}")
            return None
    
    def plot_boxplot(self, data, columns, title=None):
        """
        Plot boxplot
        
        Args:
            data: Input data
            columns: List of columns
            title: Plot title
        """
        try:
            plt.figure(figsize=self.figsize)
            data[columns].boxplot()
            plt.ylabel('Value')
            plt.title(title or 'Boxplot')
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            return plt.gcf()
        except Exception as e:
            logger.error(f"Error plotting boxplot: {e}")
            return None
    
    def plot_correlation_matrix(self, data, title=None):
        """
        Plot correlation matrix
        
        Args:
            data: Input data
            title: Plot title
        """
        try:
            plt.figure(figsize=self.figsize)
            corr_matrix = data.corr()
            sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0)
            plt.title(title or 'Correlation Matrix')
            plt.tight_layout()
            return plt.gcf()
        except Exception as e:
            logger.error(f"Error plotting correlation matrix: {e}")
            return None
    
    def plot_confusion_matrix(self, cm, labels=['No Disease', 'Disease'], title=None):
        """
        Plot confusion matrix
        
        Args:
            cm: Confusion matrix
            labels: Class labels
            title: Plot title
        """
        try:
            plt.figure(figsize=(8, 6))
            sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                       xticklabels=labels, yticklabels=labels)
            plt.ylabel('True Label')
            plt.xlabel('Predicted Label')
            plt.title(title or 'Confusion Matrix')
            plt.tight_layout()
            return plt.gcf()
        except Exception as e:
            logger.error(f"Error plotting confusion matrix: {e}")
            return None
    
    def plot_roc_curve(self, fpr, tpr, auc_score, title=None):
        """
        Plot ROC curve
        
        Args:
            fpr: False positive rate
            tpr: True positive rate
            auc_score: AUC score
            title: Plot title
        """
        try:
            plt.figure(figsize=(8, 6))
            plt.plot(fpr, tpr, color='darkorange', lw=2, 
                    label=f'ROC curve (AUC = {auc_score:.2f})')
            plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', label='Random')
            plt.xlim([0.0, 1.0])
            plt.ylim([0.0, 1.05])
            plt.xlabel('False Positive Rate')
            plt.ylabel('True Positive Rate')
            plt.title(title or 'ROC Curve')
            plt.legend(loc="lower right")
            plt.tight_layout()
            return plt.gcf()
        except Exception as e:
            logger.error(f"Error plotting ROC curve: {e}")
            return None
    
    def plot_feature_importance(self, features, importances, title=None):
        """
        Plot feature importance
        
        Args:
            features: Feature names
            importances: Feature importances
            title: Plot title
        """
        try:
            # Sort by importance
            indices = np.argsort(importances)[::-1]
            features = [features[i] for i in indices]
            importances = importances[indices]
            
            plt.figure(figsize=self.figsize)
            plt.bar(range(len(importances)), importances)
            plt.xticks(range(len(importances)), features, rotation=45, ha='right')
            plt.ylabel('Importance')
            plt.title(title or 'Feature Importance')
            plt.tight_layout()
            return plt.gcf()
        except Exception as e:
            logger.error(f"Error plotting feature importance: {e}")
            return None
    
    def plot_scatter(self, x, y, data=None, title=None, hue=None):
        """
        Plot scatter plot
        
        Args:
            x: X column
            y: Y column
            data: Input data
            title: Plot title
            hue: Column for color coding
        """
        try:
            plt.figure(figsize=self.figsize)
            if data is not None:
                sns.scatterplot(x=x, y=y, data=data, hue=hue)
            else:
                plt.scatter(x, y)
            plt.xlabel(x)
            plt.ylabel(y)
            plt.title(title or 'Scatter Plot')
            plt.tight_layout()
            return plt.gcf()
        except Exception as e:
            logger.error(f"Error plotting scatter: {e}")
            return None
    
    def plot_metrics_comparison(self, metrics_dict, title=None):
        """
        Plot metrics comparison
        
        Args:
            metrics_dict: Dictionary of metrics
            title: Plot title
        """
        try:
            plt.figure(figsize=(10, 6))
            metrics_names = list(metrics_dict.keys())
            metrics_values = list(metrics_dict.values())
            
            plt.bar(metrics_names, metrics_values, color='steelblue')
            plt.ylabel('Score')
            plt.xticks(rotation=45, ha='right')
            plt.title(title or 'Metrics Comparison')
            plt.ylim([0, 1])
            for i, v in enumerate(metrics_values):
                plt.text(i, v + 0.02, f'{v:.3f}', ha='center')
            plt.tight_layout()
            return plt.gcf()
        except Exception as e:
            logger.error(f"Error plotting metrics comparison: {e}")
            return None
