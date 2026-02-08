from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="AI Phishing Detection System")

# CORS setup for frontend and extension
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# CORS setup for frontend and extension
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class URLScanRequest(BaseModel):
    url: str

class TextScanRequest(BaseModel):
    text: str

@app.get("/")
def read_root():
    return {"message": "AI Phishing Detection System API is running"}

import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer

from feature_extractor import get_feature_vector

# Load model (vectorizer not needed for feature-based model)
MODEL_PATH = os.path.join(os.path.dirname(__file__), "../ml_models")

try:
    with open(os.path.join(MODEL_PATH, 'model.pkl'), 'rb') as f:
        model = pickle.load(f)
except FileNotFoundError:
    model = None
    print(f"URL Model not found at {MODEL_PATH}. Please train the model first.")

@app.post("/scan/url")
def scan_url(request: URLScanRequest):
    if not model:
        return {"url": request.url, "status": "error", "error": "Model not loaded"}
    
    # 1. Extract features
    features = get_feature_vector(request.url)
    
    # 2. Predict
    # Reshape for single sample
    prediction = model.predict([features])[0]
    probabilities = model.predict_proba([features])[0]
    
    # Class 1 is phishing, Class 0 is safe
    result = "phishing" if prediction == 1 else "safe"
    score = probabilities[1] # Probability of being phishing
    
    return {"url": request.url, "status": result, "score": float(score)}

@app.post("/scan/text")
def scan_text(request: TextScanRequest):
    # Load model if not already loaded (lazy loading for this example or global load)
    MODEL_PATH = os.path.join(os.path.dirname(__file__), "../ml_models")
    try:
        with open(os.path.join(MODEL_PATH, 'text_model.pkl'), 'rb') as f:
            text_model = pickle.load(f)
    except FileNotFoundError:
        return {"text_preview": request.text[:50], "error": "Text model not found"}

    # Predict
    prediction = text_model.predict([request.text])[0]
    probabilities = text_model.predict_proba([request.text])[0]
    
    status = "phishing" if prediction == 1 else "safe"
    score = probabilities[1] if len(probabilities) > 1 else 0.0
    
    # DB saving skipped as per user request to postpone DB/Firebase
    
    return {"text_preview": request.text[:50] + "...", "status": status, "score": float(score)}

