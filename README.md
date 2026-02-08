# AI Phishing Detection System

This project contains a full-stack AI-powered phishing detection system.

## Components
1. **Backend**: FastAPI (Python)
2. **Frontend**: React + TailwindCSS (Vite)
3. **Extension**: Chrome Extension (Manifest V3)
4. **ML Engine**: Scikit-learn Random Forest & Naive Bayes

## Quick Start (Docker)
The easiest way to run the application is using Docker.
```bash
docker-compose up --build
```
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **Docs**: http://localhost:8000/docs

## Manual Setup

### 1. Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### 2. ML Models (Training)
The system is configured to use your datasets automatically. Run these commands to train:

**URL Model** (Uses `Phishing_Legitimate_full.csv`):
```bash
python ml_engine/train_model.py
```

**Text Model** (Uses `spam.csv` and `phishing_email.csv`):
```bash
python ml_engine/train_text_model.py
```

### 3. Frontend
```bash
cd frontend
npm install
npm run dev
```

### 4. Chrome Extension
1. Open Chrome and go to `chrome://extensions/`.
2. Enable "Developer mode" (top right).
3. Click "Load unpacked".
4. Select the `extension` folder in this project.
5. The extension will check URLs in real-time as you browse.

## Testing
To run the automated API tests:
```bash
cd backend
pytest
```
