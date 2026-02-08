import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
import pickle
import os

# Create dummy dataset or load real one
datasets_dir = os.path.join(os.path.dirname(__file__), 'datasets')
url_dataset_path = os.path.join(datasets_dir, 'archive (6)', 'Phishing_Legitimate_full.csv')

# Feature columns we support (must match feature_extractor.py)
SELECTED_FEATURES = [
    'NumDots', 'UrlLength', 'NumDash', 'AtSymbol',
    'TildeSymbol', 'NumUnderscore', 'NumPercent', 'NumQueryComponents',
    'NumAmpersand', 'NumHash', 'NumNumericChars', 'NoHttps',
    'IpAddress', 'HostnameLength', 'PathLength', 'QueryLength',
    'DoubleSlashInPath'
]

if os.path.exists(url_dataset_path):
    print(f"Loading dataset from {url_dataset_path}...")
    try:
        df = pd.read_csv(url_dataset_path)
        
        # Handle label column name
        if 'CLASS_LABEL' in df.columns:
            df.rename(columns={'CLASS_LABEL': 'label'}, inplace=True)
            
        # Verify all selected features exist
        missing_cols = [col for col in SELECTED_FEATURES if col not in df.columns]
        if missing_cols:
            print(f"Error: Dataset missing required feature columns: {missing_cols}. Reverting to dummy data.")
            df = None
        else:
            # Keep only selected features + label
            df = df[SELECTED_FEATURES + ['label']]
            print(f"Training on {len(df)} samples with {len(SELECTED_FEATURES)} features.")
            
    except Exception as e:
        print(f"Error loading dataset: {e}. Reverting to dummy data.")
        df = None
else:
    print(f"Dataset not found at {url_dataset_path}")
    df = None

# Dummy Data Fallback (re-engineered for features)
if df is None:
    print("Using dummy dataset with synthetic features...")
    # Generate some dummy feature data
    data = []
    labels = []
    # Safe samples (approx smaller values for features)
    for _ in range(50):
        data.append([2, 50, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 15, 20, 0, 0])
        labels.append(0)
    # Phishing samples (approx larger/suspicious values)
    for _ in range(50):
        data.append([5, 120, 3, 1, 0, 2, 1, 2, 1, 0, 5, 1, 1, 30, 50, 10, 1])
        labels.append(1)
        
    df = pd.DataFrame(data, columns=SELECTED_FEATURES)
    df['label'] = labels

# Train Model
X = df[SELECTED_FEATURES]
y = df['label'].astype(int)

# Use Random Forest
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# Save model
models_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'ml_models')
os.makedirs(models_dir, exist_ok=True)

model_path = os.path.join(models_dir, 'model.pkl')
with open(model_path, 'wb') as f:
    pickle.dump(model, f)

print(f"URL classification model trained on {len(X)} samples and saved to {model_path}.")
print("Using features:", ", ".join(SELECTED_FEATURES))

# Note: We no longer need vectorizer.pkl for URLs
if os.path.exists(os.path.join(models_dir, 'vectorizer.pkl')):
    print("Replacing vectorizer.pkl with a simple marker or removing it (not used for feature-based model).")
