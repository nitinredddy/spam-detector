from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib

# Correct path — because main.py is inside /api but model.pkl is inside /model
MODEL_PATH = "../model/model.pkl"

# Load model once at startup
model = joblib.load(MODEL_PATH)

app = FastAPI(
    title="SMS Spam Detection API",
    description="Predict spam/ham using Logistic Regression model",
    version="1.0.0"
)

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],     # in production, replace with your Vercel URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class MessageInput(BaseModel):
    message: str

@app.get("/")
def root():
    return {"status": "ok", "message": "SMS Spam Classifier API"}

@app.post("/predict")
def predict(data: MessageInput):
    text = data.message

    # For SVM: use .decision_function() instead of predict_proba
    decision = model.decision_function([text])[0]   # real number (+ve = spam, -ve = ham)

    pred = model.predict([text])[0]  # 0 or 1
    
    # Convert decision score to pseudo-probability using sigmoid
    import math
    confidence = 1 / (1 + math.exp(-abs(decision)))   # 0–1 scale

    label_str = "spam" if pred == 1 else "ham"

    return {
        "label": label_str,
        "confidence": round(confidence, 4)
    }
