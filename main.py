import step1_data_loading
import step2_data_cleaning
# import step3_eda
# import step4_hypothesis_testing
# import step5_feature_engineering
# import step6_ml_models
# import step7_advanced_evaluation
# import step8_sql_integration
# import step9_dashboard

def main():
    """
    Main function to run the churn analysis pipeline.
    """
    print("Starting the churn analysis pipeline...")

    # Step 1: Data Loading
    df = step1_data_loading.load_and_understand_data()

    # Step 2: Data Cleaning
    df_cleaned = step2_data_cleaning.clean_and_preprocess_data(df.copy())

    # # Step 3: Exploratory Data Analysis
    # step3_eda.perform_eda(df_cleaned.copy())

    # # Step 4: Hypothesis Testing
    # step4_hypothesis_testing.run_hypothesis_tests(df_cleaned.copy())

    # # Step 5: Feature Engineering
    # df_featured = step5_feature_engineering.engineer_features(df_cleaned.copy())

    # # Step 6: Machine Learning Models
    # X_test, y_test, models = step6_ml_models.train_and_evaluate_models(df_featured.copy())

    # # Step 7: Advanced Evaluation
    # step7_advanced_evaluation.perform_advanced_evaluation(X_test, y_test, models)

    # # Step 8: SQL Integration
    # step8_sql_integration.run_sql_integration(df.copy())

    # # Step 9: Run Dashboard
    print("Step 9: Running Dashboard...")
    print("To run the dashboard, execute: streamlit run step9_dashboard.py")
    # step9_dashboard.run_dashboard()

    print("\nPipeline finished successfully!")

if __name__ == "__main__":
    main()

if __name__ == "__main__":
    main()
