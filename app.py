from fastapi import FastAPI
import numpy as np
from model import load_model
from alerts import send_email_alert, send_sms_alert, send_webhook_alert

app = FastAPI()
model = load_model()

@app.post("/predict")
def predict(value: float):

    pred = model.predict([[value]])

    if pred[0] == -1:
        msg = f"Anomaly detected: {value}"
        send_email_alert(msg)
        send_sms_alert(msg)
        send_webhook_alert(msg)

        return {"prediction": "anomaly"}

    return {"prediction": "normal"}