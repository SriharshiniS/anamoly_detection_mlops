import requests

def send_email_alert(msg):
    print(f"[EMAIL ALERT] {msg}")
    # integrate SMTP here in real system

def send_sms_alert(msg):
    print(f"[SMS ALERT] {msg}")
    # integrate Twilio here

def send_webhook_alert(msg):
    url = "https://webhook.site/test"
    requests.post(url, json={"alert": msg})
    print("[WEBHOOK SENT]")