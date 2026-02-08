import sys
import os

# Add parent directory to path to import main
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from main import app
import pytest

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "AI Phishing Detection System API is running"}

def test_scan_url_safe():
    # Ensure models exist or mock them. For this test, we assume models are loaded.
    # If not loaded, the API returns an error, which we should handle.
    model_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ml_models", "model.pkl")
    if not os.path.exists(model_path):
        pytest.skip("ML model not found, skipping inference test")
    
    response = client.post("/scan/url", json={"url": "http://google.com"})
    assert response.status_code == 200
    json_response = response.json()
    
    if "error" in json_response:
        pytest.fail(f"API returned error: {json_response['error']}")
        
    assert "status" in json_response
    assert "score" in json_response
    assert json_response["status"] in ["safe", "phishing"]

def test_scan_text_phishing():
    if not os.path.exists("ml_models/text_model.pkl"):
        pytest.skip("Text model not found, skipping inference test")

    phishing_text = "Urgent! Your account is compromised. Click here to reset password."
    response = client.post("/scan/text", json={"text": phishing_text})
    assert response.status_code == 200
    json_response = response.json()
    assert json_response["status"] == "phishing"

def test_scan_text_safe():
    if not os.path.exists("ml_models/text_model.pkl"):
        pytest.skip("Text model not found, skipping inference test")

    safe_text = "Hello, are we still meeting for lunch today?"
    response = client.post("/scan/text", json={"text": safe_text})
    assert response.status_code == 200
    json_response = response.json()
    assert json_response["status"] == "safe"
