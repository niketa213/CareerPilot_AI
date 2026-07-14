import os
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from utils import clean_text

MODEL_PATH = "models/job_model.pkl"

def train_model(csv_path="data/train_data.csv"):
    df = pd.read_csv(csv_path)
    if "text" not in df.columns or "label" not in df.columns:
        raise ValueError("train_data.csv must have text and label columns")

    X = df["text"].fillna("").map(clean_text)
    y = df["label"]

    vec = TfidfVectorizer(max_features=5000)
    Xv = vec.fit_transform(X)

    model = LogisticRegression(max_iter=1000)
    model.fit(Xv, y)

    joblib.dump({"vectorizer": vec, "model": model}, MODEL_PATH)
    return True

def load_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    return None

def predict_role(text):
    bundle = load_model()
    if not bundle:
        return "Model not trained"
    vec = bundle["vectorizer"]
    model = bundle["model"]
    X = vec.transform([clean_text(text)])
    return model.predict(X)[0]