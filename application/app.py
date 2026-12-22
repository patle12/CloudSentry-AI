
from datetime import datetime, timezone
from flask import Flask, jsonify, render_template
from dotenv import load_dotenv
import psutil
import time
import os
import base64
from email.message import EmailMessage
from pathlib import Path
from collections import deque
from statistics import mean, pstdev

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

app = Flask(__name__)
load_dotenv()

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
RECEIVER_EMAIL = os.getenv("RECEIVER_EMAIL")

BASE_DIR = Path(__file__).resolve().parent.parent
TOKEN_FILE = Path(
    os.getenv("TOKEN_FILE", str(BASE_DIR / "token.json"))
)

SCOPES = ["https://www.googleapis.com/auth/gmail.send"]

cpu_history = deque(maxlen=20)
ram_history = deque(maxlen=20)
alert_history = deque(maxlen=50)

active_alerts = {"CPU": False, "RAM": False}
alert_cooldown = {"CPU": 0, "RAM": 0}
COOLDOWN_SECONDS = 60


def send_email_alert(metric, usage, status):
    if not all([SENDER_EMAIL, RECEIVER_EMAIL]):
        print("EMAIL ERROR: Sender or receiver email missing", flush=True)
        return False

    try:
        if not TOKEN_FILE.exists():
            print("EMAIL ERROR: token.json not found", flush=True)
            return False

        creds = Credentials.from_authorized_user_file(
            str(TOKEN_FILE), SCOPES
        )

        if creds.expired and creds.refresh_token:
            creds.refresh(Request())
            TOKEN_FILE.write_text(
                creds.to_json(), encoding="utf-8"
            )

        if not creds.valid:
            print("EMAIL ERROR: Gmail authorization is invalid", flush=True)
            return False

        message = EmailMessage()
        message["To"] = RECEIVER_EMAIL
        message["From"] = SENDER_EMAIL
        message["Subject"] = f"CloudSentry AI Alert: {metric}"

        message.set_content(
            f"CloudSentry AI - Anomaly Alert\n\n"
            f"Metric: {metric}\n"
            f"Usage: {usage}%\n"
            f"Status: {status}\n"
            f"Time: {datetime.now(timezone.utc).isoformat()}\n\n"
            "Please check your CloudSentry AI dashboard."
        )

        encoded_message = base64.urlsafe_b64encode(
            message.as_bytes()
        ).decode()

        service = build("gmail", "v1", credentials=creds)

        service.users().messages().send(
            userId="me",
            body={"raw": encoded_message}
        ).execute()

        print(f"EMAIL SENT: {metric} alert", flush=True)
        return True

    except Exception as error:
        print(f"EMAIL FAILED: {error}", flush=True)
        return False


def detect_anomaly(current_value, history):
    if len(history) < 5:
        history.append(current_value)
        return False

    average = mean(history)
    deviation = pstdev(history)
    threshold = max(15, 2.5 * deviation)

    is_anomaly = current_value > average + threshold

    history.append(current_value)
    return is_anomaly


def save_alert(metric, usage, status):
    alert_history.appendleft({
        "metric": metric,
        "usage": usage,
        "status": status,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


def manage_alert(metric, usage, status):
    current_time = time.time()

    if status == "NORMAL":
        active_alerts[metric] = False

    elif current_time - alert_cooldown[metric] >= COOLDOWN_SECONDS:
        save_alert(metric, usage, status)
        alert_cooldown[metric] = current_time
        active_alerts[metric] = True
        send_email_alert(metric, usage, status)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "cloudsentry-api"
    })


@app.route("/alerts")
def alerts():
    return jsonify({
        "total_alerts": len(alert_history),
        "alerts": list(alert_history)
    })


@app.route("/metrics")
def metrics():
    cpu_usage = psutil.cpu_percent(interval=1)
    ram_usage = psutil.virtual_memory().percent

    cpu_anomaly = detect_anomaly(cpu_usage, cpu_history)
    ram_anomaly = detect_anomaly(ram_usage, ram_history)

    if cpu_usage >= 80:
        cpu_status = "HIGH CPU ALERT"
    elif cpu_anomaly:
        cpu_status = "CPU ANOMALY DETECTED"
    else:
        cpu_status = "NORMAL"

    if ram_usage >= 80:
        ram_status = "HIGH RAM ALERT"
    elif ram_anomaly:
        ram_status = "RAM ANOMALY DETECTED"
    else:
        ram_status = "NORMAL"

    manage_alert("CPU", cpu_usage, cpu_status)
    manage_alert("RAM", ram_usage, ram_status)

    return jsonify({
        "cpu_usage": cpu_usage,
        "cpu_status": cpu_status,
        "ram_usage": ram_usage,
        "ram_status": ram_status,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


@app.route("/test-email", methods=["POST"])
def test_email():
    success = send_email_alert(
        "TEST CPU",
        85,
        "HIGH CPU ALERT - MANUAL TEST"
    )

    if success:
        return jsonify({
            "status": "success",
            "message": "Test email sent successfully"
        }), 200

    return jsonify({
        "status": "error",
        "message": "Test email failed. Check container logs."
    }), 500


@app.route("/test-alert", methods=["POST"])
def test_alert():
    manage_alert(
        "CPU",
        85,
        "HIGH CPU ALERT - AUTOMATIC TEST"
    )
    return jsonify({
        "status": "success",
        "message": "Automatic CPU alert test triggered"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

