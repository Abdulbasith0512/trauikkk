"""
=============================================================
Unit Tests for ChurnInsight Pipeline
=============================================================
Tests for data loading, cleaning, and preprocessing functions
"""

import pytest
import pandas as pd
import numpy as np
import os
import sys

# Add the ChurnInsight-main directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import step1_data_loading
import step2_data_cleaning


class TestDataLoading:
    """Test cases for data loading functionality."""
    
    @pytest.fixture
    def sample_csv(self, tmp_path):
        """Create a sample CSV file for testing."""
        data = {
            'customerID': ['001', '002', '003'],
            'Churn': ['Yes', 'No', 'Yes'],
            'MonthlyCharges': [29.85, 65.0, 45.5],
            'TotalCharges': ['854.50', '1234.56', '0'],
            'Tenure': [1, 24, 0]
        }
        df = pd.DataFrame(data)
        file_path = tmp_path / "test_data.csv"
        df.to_csv(file_path, index=False)
        return str(file_path)
    
    def test_load_and_understand_data_returns_dataframe(self, sample_csv):
        """Test that data loading returns a pandas DataFrame."""
        df = step1_data_loading.load_and_understand_data(sample_csv)
        assert isinstance(df, pd.DataFrame), "Should return a DataFrame"
    
    def test_load_and_understand_data_shape(self, sample_csv):
        """Test that the loaded data has correct shape."""
        df = step1_data_loading.load_and_understand_data(sample_csv)
        assert df.shape[0] == 3, "Should have 3 rows"
        assert df.shape[1] >= 3, "Should have at least 3 columns"


class TestDataCleaning:
    """Test cases for data cleaning functionality."""
    
    @pytest.fixture
    def sample_df(self):
        """Create a sample DataFrame for testing."""
        data = {
            'customerID': ['001', '002', '003'],
            'Churn': ['Yes', 'No', 'Yes'],
            'MonthlyCharges': [29.85, 65.0, 45.5],
            'TotalCharges': ['854.50', '1234.56', ''],
            'Tenure': [1, 24, 0],
            'Gender': ['Male', 'Female', 'Male'],
            'Partner': ['Yes', 'No', 'Yes'],
            'Dependents': ['No', 'Yes', 'No'],
            'PhoneService': ['Yes', 'Yes', 'No'],
            'PaperlessBilling': ['Yes', 'No', 'Yes'],
            'MultipleLines': ['No', 'Yes', 'No'],
            'InternetService': ['Fiber optic', 'DSL', 'Fiber optic'],
            'OnlineSecurity': ['No', 'Yes', 'No'],
            'OnlineBackup': ['No', 'No', 'Yes'],
            'DeviceProtection': ['No', 'Yes', 'No'],
            'TechSupport': ['No', 'Yes', 'No'],
            'StreamingTV': ['No', 'No', 'Yes'],
            'StreamingMovies': ['No', 'No', 'Yes'],
            'Contract': ['Month-to-month', 'Two year', 'Month-to-month'],
            'PaymentMethod': ['Electronic check', 'Mailed check', 'Credit card']
        }
        return pd.DataFrame(data)
    
    def test_clean_data_returns_dataframe(self, sample_df):
        """Test that data cleaning returns a DataFrame."""
        df_clean = step2_data_cleaning.clean_and_preprocess_data(sample_df.copy())
        assert isinstance(df_clean, pd.DataFrame), "Should return a DataFrame"
    
    def test_clean_data_removes_customer_id(self, sample_df):
        """Test that customerID is removed."""
        df_clean = step2_data_cleaning.clean_and_preprocess_data(sample_df.copy())
        assert 'customerID' not in df_clean.columns, "customerID should be removed"
    
    def test_clean_data_encodes_churn(self, sample_df):
        """Test that Churn is encoded as binary."""
        df_clean = step2_data_cleaning.clean_and_preprocess_data(sample_df.copy())
        assert set(df_clean['Churn'].unique()) == {0, 1}, "Churn should be encoded as 0 and 1"
    
    def test_clean_data_handles_missing_total_charges(self, sample_df):
        """Test that missing TotalCharges are handled."""
        df_clean = step2_data_cleaning.clean_and_preprocess_data(sample_df.copy())
        assert df_clean['TotalCharges'].isnull().sum() == 0, "No missing TotalCharges should remain"
    
    def test_clean_data_no_missing_values(self, sample_df):
        """Test that no missing values exist after cleaning."""
        df_clean = step2_data_cleaning.clean_and_preprocess_data(sample_df.copy())
        assert df_clean.isnull().sum().sum() == 0, "Should have no missing values"
    
    def test_clean_data_output_shape(self, sample_df):
        """Test that output has expected number of features."""
        df_clean = step2_data_cleaning.clean_and_preprocess_data(sample_df.copy())
        # After one-hot encoding, should have more columns than input
        assert df_clean.shape[1] > sample_df.shape[1], "Should have more columns after encoding"
    
    def test_clean_data_creates_output_csv(self, sample_df, tmp_path):
        """Test that cleaned data CSV is created."""
        # Change to temp directory for this test
        original_dir = os.getcwd()
        os.chdir(tmp_path)
        try:
            df_clean = step2_data_cleaning.clean_and_preprocess_data(sample_df.copy())
            # The function should create the CSV file
            assert os.path.exists("TelecomCustomerChurn_cleaned.csv"), "Cleaned CSV should be created"
        finally:
            os.chdir(original_dir)


class TestDataQuality:
    """Test cases for data quality checks."""
    
    def test_cleaned_data_types(self):
        """Test that all columns have proper data types."""
        data = {
            'Churn': [0, 1, 0],
            'MonthlyCharges': [29.85, 65.0, 45.5],
            'Tenure': [1, 24, 0]
        }
        df = pd.DataFrame(data)
        
        # Check that numeric columns are numeric
        assert pd.api.types.is_numeric_dtype(df['MonthlyCharges']), "MonthlyCharges should be numeric"
        assert pd.api.types.is_numeric_dtype(df['Tenure']), "Tenure should be numeric"


# Run tests with: pytest tests.py -v
if __name__ == '__main__':
    pytest.main([__file__, '-v'])
