"""
Configuration Module for ChurnInsight
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ══════════════════════════════════════════════════════════════
# DATABASE CONFIGURATION
# ══════════════════════════════════════════════════════════════
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///telecom_churn.db')
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_USER = os.getenv('DB_USER', 'admin')
DB_PASSWORD = os.getenv('DB_PASSWORD', 'password')
DB_NAME = os.getenv('DB_NAME', 'churninsight')

# ══════════════════════════════════════════════════════════════
# MODEL CONFIGURATION
# ══════════════════════════════════════════════════════════════
MODEL_NAME = os.getenv('MODEL_NAME', 'xgboost')
RANDOM_STATE = int(os.getenv('RANDOM_STATE', '42'))
TEST_SIZE = float(os.getenv('TEST_SIZE', '0.2'))
CV_FOLDS = 5

# ══════════════════════════════════════════════════════════════
# DATA PATHS
# ══════════════════════════════════════════════════════════════
RAW_DATA_PATH = 'TelecomCustomerChurn.csv'
CLEANED_DATA_PATH = 'TelecomCustomerChurn_cleaned.csv'
FEATURED_DATA_PATH = 'TelecomChurn_featured.csv'
ENCODED_DATA_PATH = 'TelecomChurn_encoded.csv'

# ══════════════════════════════════════════════════════════════
# LOGGING CONFIGURATION
# ══════════════════════════════════════════════════════════════
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = os.getenv('LOG_FILE', 'logs/app.log')
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

# ══════════════════════════════════════════════════════════════
# FEATURE FLAGS
# ══════════════════════════════════════════════════════════════
ENABLE_SHAP_ANALYSIS = os.getenv('ENABLE_SHAP_ANALYSIS', 'true').lower() == 'true'
ENABLE_ADVANCED_MODELS = os.getenv('ENABLE_ADVANCED_MODELS', 'true').lower() == 'true'
CACHE_PREDICTIONS = os.getenv('CACHE_PREDICTIONS', 'true').lower() == 'true'

# ══════════════════════════════════════════════════════════════
# MODEL HYPERPARAMETERS
# ══════════════════════════════════════════════════════════════
XGBOOST_PARAMS = {
    'n_estimators': 200,
    'max_depth': 5,
    'learning_rate': 0.1,
    'subsample': 0.8,
    'colsample_bytree': 0.8,
    'random_state': RANDOM_STATE,
}

LIGHTGBM_PARAMS = {
    'n_estimators': 200,
    'max_depth': 7,
    'learning_rate': 0.1,
    'num_leaves': 50,
    'random_state': RANDOM_STATE,
}

# ══════════════════════════════════════════════════════════════
# EVALUATION METRICS
# ══════════════════════════════════════════════════════════════
EVALUATION_METRICS = [
    'accuracy',
    'precision',
    'recall',
    'f1',
    'roc_auc',
]

# ══════════════════════════════════════════════════════════════
# FEATURE ENGINEERING
# ══════════════════════════════════════════════════════════════
TENURE_BINS = [0, 12, 24, 48, 72]
TENURE_LABELS = ['0-12m', '12-24m', '24-48m', '48-72m']

# ══════════════════════════════════════════════════════════════
# CATEGORICAL COLUMNS
# ══════════════════════════════════════════════════════════════
BINARY_FEATURES = [
    'Partner', 'Dependents', 'PhoneService', 'PaperlessBilling'
]

MULTI_CAT_FEATURES = [
    'MultipleLines', 'InternetService', 'OnlineSecurity',
    'OnlineBackup', 'DeviceProtection', 'TechSupport',
    'StreamingTV', 'StreamingMovies', 'Contract', 'PaymentMethod'
]

# ══════════════════════════════════════════════════════════════
# API CONFIGURATION
# ══════════════════════════════════════════════════════════════
API_PORT = int(os.getenv('API_PORT', '8000'))
API_WORKERS = int(os.getenv('API_WORKERS', '4'))

# ══════════════════════════════════════════════════════════════
# MONITORING
# ══════════════════════════════════════════════════════════════
ENABLE_MONITORING = os.getenv('ENABLE_MONITORING', 'true').lower() == 'true'
MONITOR_INTERVAL = int(os.getenv('MONITOR_INTERVAL', '300'))
