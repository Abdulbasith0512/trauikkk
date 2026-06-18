"""
=============================================================
STEP 6B: Advanced Machine Learning Models
=============================================================
Telecom Customer Churn Prediction
Models: XGBoost, LightGBM with Hyperparameter Tuning
=============================================================
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, classification_report, confusion_matrix
)
import xgboost as xgb
import lightgbm as lgb
import warnings
warnings.filterwarnings("ignore")

# ── Style Setup ──────────────────────────────────────────────
sns.set_style("whitegrid")
plt.rcParams["figure.dpi"] = 120
plt.rcParams["font.size"] = 10

def train_advanced_models(df):
    """
    Trains advanced ML models (XGBoost, LightGBM) with hyperparameter tuning.
    
    Args:
        df (pd.DataFrame): The feature-engineered dataframe.
        
    Returns:
        tuple: (X_test, y_test, trained_models_dict, cv_results_dict)
    """
    print("─" * 65)
    print("STEP 6B: ADVANCED MACHINE LEARNING MODELS")
    print("─" * 65)

    # ── Prepare Data ────────────────────────────────────────────
    X = df.drop(columns=["Churn"])
    y = df["Churn"]
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\n  Dataset split:")
    print(f"  Training set: {X_train.shape[0]} samples")
    print(f"  Test set:     {X_test.shape[0]} samples")
    print(f"  Class distribution (train): {dict(y_train.value_counts())}")
    print(f"  Churn rate (train): {y_train.mean()*100:.1f}%\n")

    # ══════════════════════════════════════════════════════════════
    # 1. XGBOOST WITH HYPERPARAMETER TUNING
    # ══════════════════════════════════════════════════════════════
    print("=" * 65)
    print("  XGBoost with GridSearchCV (Hyperparameter Tuning)")
    print("=" * 65)
    
    xgb_params = {
        'n_estimators': [100, 200],
        'max_depth': [3, 5, 7],
        'learning_rate': [0.01, 0.1],
        'subsample': [0.8, 1.0],
    }
    
    xgb_model = xgb.XGBClassifier(random_state=42, use_label_encoder=False, eval_metric='logloss')
    xgb_grid = GridSearchCV(xgb_model, xgb_params, cv=5, scoring='roc_auc', n_jobs=-1, verbose=0)
    
    print("  Training XGBoost with GridSearchCV...")
    xgb_grid.fit(X_train, y_train)
    
    print(f"  Best parameters: {xgb_grid.best_params_}")
    print(f"  Best CV score (AUC): {xgb_grid.best_score_:.4f}\n")
    
    xgb_pred = xgb_grid.predict(X_test)
    xgb_pred_proba = xgb_grid.predict_proba(X_test)[:, 1]
    
    print(f"  XGBoost Performance on Test Set:")
    print(f"    Accuracy:  {accuracy_score(y_test, xgb_pred):.4f}")
    print(f"    Precision: {precision_score(y_test, xgb_pred):.4f}")
    print(f"    Recall:    {recall_score(y_test, xgb_pred):.4f}")
    print(f"    F1-Score:  {f1_score(y_test, xgb_pred):.4f}")
    print(f"    ROC-AUC:   {roc_auc_score(y_test, xgb_pred_proba):.4f}\n")

    # ══════════════════════════════════════════════════════════════
    # 2. LIGHTGBM WITH HYPERPARAMETER TUNING
    # ══════════════════════════════════════════════════════════════
    print("=" * 65)
    print("  LightGBM with GridSearchCV (Hyperparameter Tuning)")
    print("=" * 65)
    
    lgb_params = {
        'n_estimators': [100, 200],
        'max_depth': [3, 5, 7],
        'learning_rate': [0.01, 0.1],
        'num_leaves': [31, 50],
    }
    
    lgb_model = lgb.LGBMClassifier(random_state=42, verbose=-1)
    lgb_grid = GridSearchCV(lgb_model, lgb_params, cv=5, scoring='roc_auc', n_jobs=-1, verbose=0)
    
    print("  Training LightGBM with GridSearchCV...")
    lgb_grid.fit(X_train, y_train)
    
    print(f"  Best parameters: {lgb_grid.best_params_}")
    print(f"  Best CV score (AUC): {lgb_grid.best_score_:.4f}\n")
    
    lgb_pred = lgb_grid.predict(X_test)
    lgb_pred_proba = lgb_grid.predict_proba(X_test)[:, 1]
    
    print(f"  LightGBM Performance on Test Set:")
    print(f"    Accuracy:  {accuracy_score(y_test, lgb_pred):.4f}")
    print(f"    Precision: {precision_score(y_test, lgb_pred):.4f}")
    print(f"    Recall:    {recall_score(y_test, lgb_pred):.4f}")
    print(f"    F1-Score:  {f1_score(y_test, lgb_pred):.4f}")
    print(f"    ROC-AUC:   {roc_auc_score(y_test, lgb_pred_proba):.4f}\n")

    # ══════════════════════════════════════════════════════════════
    # 3. CROSS-VALIDATION ANALYSIS
    # ══════════════════════════════════════════════════════════════
    print("=" * 65)
    print("  K-Fold Cross-Validation Analysis (5-Fold)")
    print("=" * 65)
    
    cv_results = {}
    
    # XGBoost CV
    xgb_cv_scores = cross_val_score(xgb_grid.best_estimator_, X_train, y_train, cv=5, scoring='roc_auc')
    cv_results['XGBoost'] = xgb_cv_scores
    print(f"  XGBoost CV Scores: {xgb_cv_scores}")
    print(f"    Mean: {xgb_cv_scores.mean():.4f} (+/- {xgb_cv_scores.std():.4f})\n")
    
    # LightGBM CV
    lgb_cv_scores = cross_val_score(lgb_grid.best_estimator_, X_train, y_train, cv=5, scoring='roc_auc')
    cv_results['LightGBM'] = lgb_cv_scores
    print(f"  LightGBM CV Scores: {lgb_cv_scores}")
    print(f"    Mean: {lgb_cv_scores.mean():.4f} (+/- {lgb_cv_scores.std():.4f})\n")

    # ══════════════════════════════════════════════════════════════
    # 4. MODEL COMPARISON
    # ══════════════════════════════════════════════════════════════
    print("=" * 65)
    print("  FINAL MODEL COMPARISON")
    print("=" * 65)
    
    models_dict = {
        'XGBoost': xgb_grid.best_estimator_,
        'LightGBM': lgb_grid.best_estimator_,
    }
    
    comparison_results = []
    for model_name, model in models_dict.items():
        pred = model.predict(X_test)
        pred_proba = model.predict_proba(X_test)[:, 1]
        comparison_results.append({
            'Model': model_name,
            'Accuracy': accuracy_score(y_test, pred),
            'Precision': precision_score(y_test, pred),
            'Recall': recall_score(y_test, pred),
            'F1-Score': f1_score(y_test, pred),
            'ROC-AUC': roc_auc_score(y_test, pred_proba),
        })
    
    comparison_df = pd.DataFrame(comparison_results)
    print("\n" + comparison_df.to_string(index=False))
    
    print("\n  Best Model: " + comparison_df.loc[comparison_df['ROC-AUC'].idxmax(), 'Model'])
    print("=" * 65)

    return X_test, y_test, models_dict, cv_results


if __name__ == '__main__':
    df = pd.read_csv("TelecomChurn_featured.csv")
    X_test, y_test, models, cv_results = train_advanced_models(df)
