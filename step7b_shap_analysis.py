"""
=============================================================
STEP 7B: SHAP Model Explainability Analysis
=============================================================
Interpret model predictions using SHAP (SHapley Additive exPlanations)
=============================================================
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import shap
import warnings
warnings.filterwarnings("ignore")

def analyze_model_explainability(X_test, models_dict):
    """
    Performs SHAP analysis for model interpretation.
    
    Args:
        X_test (pd.DataFrame): Test features.
        models_dict (dict): Dictionary of trained models.
    """
    print("─" * 65)
    print("STEP 7B: MODEL EXPLAINABILITY ANALYSIS (SHAP)")
    print("─" * 65)
    
    # Use the best model (typically the first one or you can specify)
    model = list(models_dict.values())[0]
    model_name = list(models_dict.keys())[0]
    
    print(f"\n  Analyzing {model_name} with SHAP...\n")
    
    # ══════════════════════════════════════════════════════════════
    # 1. Create SHAP Explainer
    # ══════════════════════════════════════════════════════════════
    print("  Creating SHAP explainer...")
    
    try:
        # For tree-based models, use TreeExplainer
        explainer = shap.TreeExplainer(model)
        shap_values = explainer.shap_values(X_test)
        
        # Handle both single output and multiple outputs
        if isinstance(shap_values, list):
            shap_values = shap_values[1]  # Get positive class SHAP values
    except Exception as e:
        print(f"  Warning: TreeExplainer failed, using KernelExplainer: {e}")
        explainer = shap.KernelExplainer(model.predict_proba, X_test.sample(min(50, len(X_test))))
        shap_values = explainer.shap_values(X_test)
        if isinstance(shap_values, list):
            shap_values = shap_values[1]

    print("  ✓ SHAP values calculated\n")

    # ══════════════════════════════════════════════════════════════
    # 2. SHAP Summary Plot
    # ══════════════════════════════════════════════════════════════
    print("  Generating SHAP summary plot...")
    
    fig, ax = plt.subplots(figsize=(10, 6))
    shap.summary_plot(shap_values, X_test, plot_type="bar", show=False)
    plt.title(f"SHAP Summary Plot - {model_name} Feature Importance", fontweight='bold', fontsize=13)
    plt.tight_layout()
    plt.savefig("shap_summary_bar.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: shap_summary_bar.png\n")

    # ══════════════════════════════════════════════════════════════
    # 3. SHAP Dependence Plots (Top Features)
    # ══════════════════════════════════════════════════════════════
    print("  Generating SHAP dependence plots for top features...")
    
    # Get top features by mean absolute SHAP value
    feature_importance = np.abs(shap_values).mean(axis=0)
    top_features_idx = np.argsort(feature_importance)[-4:][::-1]
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    for idx, feature_idx in enumerate(top_features_idx):
        ax = axes[idx // 2, idx % 2]
        shap.dependence_plot(feature_idx, shap_values, X_test, ax=ax, show=False)
        ax.set_title(f"SHAP Dependence - {X_test.columns[feature_idx]}", fontweight='bold')
    
    plt.tight_layout()
    plt.savefig("shap_dependence_plots.png", dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: shap_dependence_plots.png\n")

    # ══════════════════════════════════════════════════════════════
    # 4. Feature Importance from SHAP
    # ══════════════════════════════════════════════════════════════
    print("=" * 65)
    print("  TOP 15 FEATURES (by SHAP mean absolute value)")
    print("=" * 65)
    
    feature_names = X_test.columns
    shap_importance = pd.DataFrame({
        'Feature': feature_names,
        'SHAP_Importance': np.abs(shap_values).mean(axis=0)
    }).sort_values('SHAP_Importance', ascending=False)
    
    for idx, row in shap_importance.head(15).iterrows():
        bar = "█" * int(row['SHAP_Importance'] * 100)
        print(f"  {row['Feature']:<35s} {row['SHAP_Importance']:>8.6f}  {bar}")
    
    print("\n" + "=" * 65)
    print("  SHAP Analysis Complete!")
    print("  Generated files:")
    print("    • shap_summary_bar.png")
    print("    • shap_dependence_plots.png")
    print("=" * 65)
    
    return shap_values, explainer


if __name__ == '__main__':
    import step6b_advanced_models
    
    df = pd.read_csv("TelecomChurn_featured.csv")
    X_test, y_test, models, cv_results = step6b_advanced_models.train_advanced_models(df)
    
    shap_values, explainer = analyze_model_explainability(X_test, models)
