import pandas as pd
import numpy as np
import re
import string
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, f1_score, accuracy_score

DATA_PATH = "../data/SMSSpamCollection"
MODEL_OUT = "model.pkl"

def clean_text(s):
    s = s.lower()
    s = re.sub(r"http\S+|www\S+|https\S+", " ", s)
    s = re.sub(r"\d+", " <NUM> ", s)
    s = s.translate(str.maketrans("", "", string.punctuation))
    s = re.sub(r"\s+", " ", s).strip()
    return s

def load_data(path=DATA_PATH):
    df = pd.read_csv(path, sep="\t", header=None, names=["label", "text"])
    df["label"] = df["label"].map({"ham": 0, "spam": 1})
    df["text"] = df["text"].astype(str).apply(clean_text)
    return df

def train():
    print("Loading dataset...")
    df = load_data(DATA_PATH)

    X = df["text"].values
    y = df["label"].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    vectorizer = TfidfVectorizer(ngram_range=(1, 2), max_features=25000)

    # ----- MODELS -----
    lr_pipeline = Pipeline([
        ("tfidf", vectorizer),
        ("clf", LogisticRegression(max_iter=300))
    ])

    svm_pipeline = Pipeline([
        ("tfidf", vectorizer),
        ("clf", LinearSVC())   # 🔥 SVM MODEL
    ])

    # ----- TRAIN -----
    print("\nTraining Logistic Regression...")
    lr_pipeline.fit(X_train, y_train)

    print("Training SVM (LinearSVC)...")
    svm_pipeline.fit(X_train, y_train)

    # ----- EVALUATION -----
    def eval_model(model, X_test, y_test, name):
        preds = model.predict(X_test)
        f1 = f1_score(y_test, preds)
        acc = accuracy_score(y_test, preds)

        print(f"\n{name} Results:")
        print(f"Accuracy: {acc:.4f}")
        print(f"F1 Score: {f1:.4f}")
        print(classification_report(y_test, preds, target_names=["ham", "spam"]))
        return f1

    f1_lr = eval_model(lr_pipeline, X_test, y_test, "Logistic Regression")
    f1_svm = eval_model(svm_pipeline, X_test, y_test, "SVM (LinearSVC)")

    # ----- PICK BEST MODEL -----
    if f1_svm >= f1_lr:
        best_model = svm_pipeline
        print("\nSelected Model: SVM (LinearSVC)")
    else:
        best_model = lr_pipeline
        print("\nSelected Model: Logistic Regression")

    joblib.dump(best_model, MODEL_OUT)
    print(f"\nSaved best model to: {MODEL_OUT}")

if __name__ == "__main__":
    train()
