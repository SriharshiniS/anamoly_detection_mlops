import pandas as pd
from sklearn.ensemble import IsolationForest
import mlflow
import joblib

def retrain():
    df = pd.read_csv("data/data.csv")
    X = df[["value"]]

    model = IsolationForest(contamination=0.1)
    model.fit(X)

    joblib.dump(model, "models/model.pkl")

    with mlflow.start_run():
        mlflow.log_metric("retrained", 1)
        mlflow.sklearn.log_model(model, "model")

    print("Model retrained and updated")

if __name__ == "__main__":
    retrain()