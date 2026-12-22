import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from application.app import app, cpu_history, ram_history, alert_history


class CloudSentryTests(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

        cpu_history.clear()
        ram_history.clear()
        alert_history.clear()

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "healthy")

    def test_alerts_endpoint(self):
        response = self.client.get("/alerts")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["total_alerts"], 0)

    @patch("application.app.psutil.cpu_percent", return_value=20.0)
    @patch("application.app.psutil.virtual_memory")
    def test_metrics_endpoint(self, mock_ram, mock_cpu):
        mock_ram.return_value.percent = 50.0

        response = self.client.get("/metrics")

        self.assertEqual(response.status_code, 200)
        self.assertIn("cpu_usage", response.json)
        self.assertIn("ram_usage", response.json)
        self.assertEqual(response.json["cpu_status"], "NORMAL")
        self.assertEqual(response.json["ram_status"], "NORMAL")

    @patch("application.app.send_email_alert", return_value=True)
    def test_email_endpoint(self, mock_email):
        response = self.client.post("/test-email")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "success")
        mock_email.assert_called_once()

    @patch("application.app.send_email_alert", return_value=True)
    def test_alert_endpoint(self, mock_email):
        response = self.client.post("/test-alert")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "success")
        self.assertEqual(len(alert_history), 1)
        mock_email.assert_called_once()


if __name__ == "__main__":
    unittest.main()