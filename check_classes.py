import pickle
import os

MODEL_PATH = 'ml_models/text_model.pkl'

with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

print(f"Classes: {model.classes_}")
# usually [0, 1]
