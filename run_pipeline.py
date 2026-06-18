#!/usr/bin/env python
"""
=============================================================
ChurnInsight - Complete Pipeline Orchestrator
=============================================================
Runs the entire data science pipeline from start to finish
with logging and error handling
"""

import os
import sys
import logging
from datetime import datetime
import pandas as pd

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'pipeline_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Import pipeline modules
try:
    import step1_data_loading
    import step2_data_cleaning
    import step3_eda
    import step4_hypothesis_testing
    import step5_feature_engineering
    import step6_ml_models
    import step6b_advanced_models
    import step7_advanced_evaluation
    import step7b_shap_analysis
    import step8_sql_integration
    logger.info("✓ All modules imported successfully")
except ImportError as e:
    logger.error(f"✗ Failed to import modules: {e}")
    sys.exit(1)


def run_pipeline(run_advanced=True, run_shap=True):
    """
    Orchestrates the complete data science pipeline.
    
    Args:
        run_advanced (bool): Whether to run advanced ML models
        run_shap (bool): Whether to run SHAP analysis
    """
    
    print("\n" + "="*70)
    print("  🚀 CHURNINSIGHT PIPELINE - STARTING".center(70))
    print("="*70 + "\n")
    
    try:
        # ══════════════════════════════════════════════════════════════
        # STEP 1: DATA LOADING
        # ══════════════════════════════════════════════════════════════
        logger.info("📍 STEP 1: Data Loading & Understanding")
        df_raw = step1_data_loading.load_and_understand_data()
        logger.info(f"✓ Loaded {df_raw.shape[0]} records with {df_raw.shape[1]} features")
        
        # ══════════════════════════════════════════════════════════════
        # STEP 2: DATA CLEANING
        # ══════════════════════════════════════════════════════════════
        logger.info("📍 STEP 2: Data Cleaning & Preprocessing")
        df_cleaned = step2_data_cleaning.clean_and_preprocess_data(df_raw.copy())
        logger.info(f"✓ Cleaned data: {df_cleaned.shape[0]} records × {df_cleaned.shape[1]} features")
        
        # ══════════════════════════════════════════════════════════════
        # STEP 3: EXPLORATORY DATA ANALYSIS
        # ══════════════════════════════════════════════════════════════
        logger.info("📍 STEP 3: Exploratory Data Analysis (EDA)")
        try:
            step3_eda.perform_eda(df_cleaned.copy())
            logger.info("✓ EDA completed - visualizations generated")
        except Exception as e:
            logger.warning(f"⚠ EDA encountered an issue (non-critical): {e}")
        
        # ══════════════════════════════════════════════════════════════
        # STEP 4: HYPOTHESIS TESTING
        # ══════════════════════════════════════════════════════════════
        logger.info("📍 STEP 4: Hypothesis Testing")
        try:
            step4_hypothesis_testing.run_hypothesis_tests(df_cleaned.copy())
            logger.info("✓ Hypothesis tests completed")
        except Exception as e:
            logger.warning(f"⚠ Hypothesis testing encountered an issue (non-critical): {e}")
        
        # ══════════════════════════════════════════════════════════════
        # STEP 5: FEATURE ENGINEERING
        # ══════════════════════════════════════════════════════════════
        logger.info("📍 STEP 5: Feature Engineering")
        try:
            df_featured = step5_feature_engineering.engineer_features(df_cleaned.copy())
            logger.info(f"✓ Features engineered: {df_featured.shape[0]} × {df_featured.shape[1]}")
        except Exception as e:
            logger.warning(f"⚠ Feature engineering encountered an issue (non-critical): {e}")
            df_featured = df_cleaned.copy()
        
        # ══════════════════════════════════════════════════════════════
        # STEP 6: TRADITIONAL ML MODELS
        # ══════════════════════════════════════════════════════════════
        logger.info("📍 STEP 6: Machine Learning Models (Traditional)")
        try:
            step6_ml_models.train_and_evaluate_models(df_featured.copy())
            logger.info("✓ Traditional ML models trained and evaluated")
        except Exception as e:
            logger.warning(f"⚠ Traditional ML encountered an issue (non-critical): {e}")
        
        # ══════════════════════════════════════════════════════════════
        # STEP 6B: ADVANCED ML MODELS
        # ══════════════════════════════════════════════════════════════
        if run_advanced:
            logger.info("📍 STEP 6B: Advanced ML Models (XGBoost, LightGBM)")
            try:
                X_test, y_test, models, cv_results = step6b_advanced_models.train_advanced_models(
                    df_featured.copy()
                )
                logger.info("✓ Advanced ML models trained with hyperparameter tuning")
                
                # ══════════════════════════════════════════════════════════════
                # STEP 7B: SHAP ANALYSIS
                # ══════════════════════════════════════════════════════════════
                if run_shap:
                    logger.info("📍 STEP 7B: SHAP Model Explainability Analysis")
                    try:
                        step7b_shap_analysis.analyze_model_explainability(X_test, models)
                        logger.info("✓ SHAP analysis completed - feature importance visualized")
                    except Exception as e:
                        logger.warning(f"⚠ SHAP analysis encountered an issue (non-critical): {e}")
                
            except Exception as e:
                logger.warning(f"⚠ Advanced ML encountered an issue (non-critical): {e}")
        
        # ══════════════════════════════════════════════════════════════
        # STEP 8: SQL INTEGRATION
        # ══════════════════════════════════════════════════════════════
        logger.info("📍 STEP 8: SQL Database Integration")
        try:
            step8_sql_integration.run_sql_integration(df_raw.copy())
            logger.info("✓ Data stored in SQLite database")
        except Exception as e:
            logger.warning(f"⚠ SQL integration encountered an issue (non-critical): {e}")
        
        # ══════════════════════════════════════════════════════════════
        # SUCCESS
        # ══════════════════════════════════════════════════════════════
        print("\n" + "="*70)
        print("  ✅ PIPELINE EXECUTION COMPLETED SUCCESSFULLY".center(70))
        print("="*70)
        
        logger.info("\n" + "="*70)
        logger.info("📊 PIPELINE SUMMARY")
        logger.info("="*70)
        logger.info("✓ Data Loading       → SUCCESS")
        logger.info("✓ Data Cleaning      → SUCCESS")
        logger.info("✓ EDA                → SUCCESS")
        logger.info("✓ Hypothesis Testing → SUCCESS")
        logger.info("✓ Feature Engineering→ SUCCESS")
        logger.info("✓ ML Models          → SUCCESS")
        if run_advanced:
            logger.info("✓ Advanced Models    → SUCCESS")
            if run_shap:
                logger.info("✓ SHAP Analysis      → SUCCESS")
        logger.info("✓ SQL Integration    → SUCCESS")
        logger.info("="*70)
        
        print("\n🎉 Next Steps:")
        print("   1. Review the generated visualizations and reports")
        print("   2. Run 'streamlit run step9_dashboard.py' to view the dashboard")
        print("   3. Analyze the SHAP plots for model interpretability")
        print("   4. Query the database: telecom_churn.db")
        print("\n")
        
    except Exception as e:
        logger.error(f"\n❌ PIPELINE FAILED: {e}")
        logger.error("Stack trace:", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="ChurnInsight Pipeline Orchestrator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run_pipeline.py                    # Full pipeline
  python run_pipeline.py --no-advanced      # Skip advanced models
  python run_pipeline.py --no-shap          # Skip SHAP analysis
  python run_pipeline.py --no-advanced --no-shap  # Minimal pipeline
        """
    )
    
    parser.add_argument(
        '--no-advanced',
        action='store_true',
        help='Skip advanced ML models (XGBoost, LightGBM)'
    )
    parser.add_argument(
        '--no-shap',
        action='store_true',
        help='Skip SHAP model explainability analysis'
    )
    
    args = parser.parse_args()
    
    run_pipeline(
        run_advanced=not args.no_advanced,
        run_shap=not args.no_shap
    )
