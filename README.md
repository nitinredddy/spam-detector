# 📱 SMS Spam Detection System  
**End-to-End Machine Learning Project (SVM + FastAPI + React + Vite + Tailwind)**

A clean, production-ready SMS Spam Detection system built using:

- **SVM (LinearSVC) + TF-IDF** for spam classification  
- **FastAPI** backend for real-time predictions  
- **React + Vite + TailwindCSS** for a polished frontend  
- **UCI SMS Spam Collection Dataset**  
- **Deploy-ready setup for Render (backend) and Vercel (frontend)**  

This project demonstrates a complete ML pipeline:  
model training → API → frontend → deployment.

# ⭐ Features

### 🔍 Machine Learning  
- SVM classifier with **98.9% accuracy**  
- TF-IDF vectorization with bi-grams  
- Custom preprocessing (URL removal, punctuation cleaning, number tags)  
- Confidence scores using sigmoid over decision function  
- Works on modern spam messages like:  
  *“WIN a FREE prize now!!! Call 090123456”*

### ⚡ Backend (FastAPI)
- `/predict` endpoint  
- CORS enabled  
- Loads model at startup  
- JSON response  
- Easy deploy on Render / Railway

### 🎨 Frontend (React + Vite + Tailwind)
- Clean and minimal UI  
- Paste SMS → Predict → View confidence  
- “Show message” expandable preview  
- Mobile responsive and very fast

---

# 🧠 Model Performance

| Metric | Value |
|-------|--------|
| **Accuracy** | 98.92% |
| **F1 Score (Spam)** | 0.959 |
| **Precision (Spam)** | 0.97 |
| **Recall (Spam)** | 0.95 |

### 📊 Summary  
- High recall → catches most spam  
- High precision → minimal false alarms  
- Strong generalization, almost production-grade

---

# 🧩 Project Structure

spam-detector/
│
├── api/
│ └── main.py # FastAPI backend
│
├── model/
│ ├── train.py # Training script (SVM)
│ └── model.pkl # Saved trained model
│
├── data/
│ └── SMSSpamCollection # UCI dataset
│
├── frontend/
│ ├── src/
│ │ ├── App.jsx
│ │ └── components/PredictForm.jsx
│ └── index.html
│
└── README.md

yaml
Copy code

---

# 📦 Dataset

This project uses the **UCI SMS Spam Collection dataset**, containing 5,574 labeled SMS messages:

- `ham` — normal messages  
- `spam` — scams, fake prizes, promotions  

Dataset source:  
📄 https://archive.ics.uci.edu/dataset/228/sms+spam+collection

---

# 🚀 Getting Started (Local Setup)

## 1️⃣ Clone Project
git clone https://github.com/nitinredddy/spam-detector
cd spam-detector
## 2️⃣ Backend Setup (FastAPI)
Install dependencies
    cd api
    pip install fastapi uvicorn scikit-learn pandas joblib

Run server
    uvicorn main:app --reload
Backend will run on:

    http://127.0.0.1:8000

API docs:
    http://127.0.0.1:8000/docs

## 3️⃣ Frontend Setup (React + Vite)

    cd frontend
    npm install
    npm run dev


Frontend runs on:

http://localhost:5173
Make sure .env contains:

    VITE_API_URL=http://127.0.0.1:8000

⚙️ Train the Model

cd model
pip install pandas numpy scikit-learn joblib
python train.py
This outputs:

model.pkl — trained SVM model

Evaluation metrics in terminal

🌐 Deployment
Backend (FastAPI → Render)

  1) Create new Render Web Service

  2) Add requirements.txt

  3) Start command:

        uvicorn main:app --host 0.0.0.0 --port 10000
  4) Expose port 10000

  5) Deploy 🚀

Frontend (React → Vercel)
  1) Import GitHub repo

  2) Build command:

        npm run build

  3) Output directory:

        dist

  4) Add env variable:

        VITE_API_URL=https://your-render-backend.onrender.com

##  Future Improvements
   1) Switch from SVM → DistilBERT

   2) Add message metadata (sender, length, digits count)

   3) Add spam keyword heatmap

   4) Logging & analytics dashboard

   5) Deploy backend with autoscaling

Acknowledgements
   1) UCI ML Repository

   2) scikit-learn

   3) FastAPI

   4) Vite

   5) Tailwind CSS

🎉 Final Note
This project demonstrates real-world ML deployment skills:

✔ Data cleaning
✔ Feature engineering
✔ Model training + evaluation
✔ Serving ML models via API
✔ Frontend integration
✔ Deployment pipeline