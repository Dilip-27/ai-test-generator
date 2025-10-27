import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

def train_defect_model():
    data = {
        "lines_changed": [10, 50, 5, 30, 2],
        "complexity": [0.4, 0.9, 0.2, 0.7, 0.1],
        "recent_failures": [1, 4, 0, 3, 0],
        "defect_present": [0, 1, 0, 1, 0],
    }
    df = pd.DataFrame(data)
    model = RandomForestClassifier().fit(df[["lines_changed","complexity","recent_failures"]], df["defect_present"])
    joblib.dump(model, "defect_model.pkl")
    print("Model trained and saved as defect_model.pkl")

def predict_defect(lines_changed, complexity, recent_failures):
    model = joblib.load("defect_model.pkl")
    result = model.predict([[lines_changed, complexity, recent_failures]])[0]
    return "High Risk" if result else "Low Risk"
