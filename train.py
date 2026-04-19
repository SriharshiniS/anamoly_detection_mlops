import pandas as pd
import mlflow
import mlflow.sklearn
from sklearn.ensemble import IsolationForest
import joblib

df = pd.read_csv("data/data.csv")
X = df[["value"]]

mlflow.set_experiment("anomaly_detection")

with mlflow.start_run():

    model = IsolationForest(contamination=0.05, random_state=42)
    model.fit(X)

    preds = model.predict(X)

    mlflow.log_param("contamination", 0.05)
    mlflow.log_metric("anomaly_count", sum(preds == -1))

    joblib.dump(model, "models/model.pkl")
    mlflow.sklearn.log_model(model, "model")

    print("Model trained and logged to MLflow")