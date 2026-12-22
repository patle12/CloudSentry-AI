# CloudSentry AI – Intelligent Cloud Monitoring & Anomaly Detection

## Project Overview

CloudSentry AI is an intelligent cloud monitoring and anomaly detection project designed to monitor system resources such as CPU and RAM usage and identify unusual activity.

It provides a web-based dashboard for real-time monitoring and sends email notifications when resource usage crosses defined thresholds.

## Features

- Real-time CPU monitoring
- Real-time RAM monitoring
- CPU and RAM usage graphs
- Anomaly detection
- Automatic threshold-based alerts
- Email notifications using Gmail API
- Docker containerization
- Jenkins CI/CD pipeline
- Flask-based monitoring dashboard
- Health check API

## Technologies Used

- Python
- Flask
- HTML, CSS, JavaScript
- Chart.js
- Docker
- Jenkins
- Git and GitHub
- Gmail API
- psutil

## System Architecture

1. Python collects CPU and RAM metrics using psutil.
2. Flask provides monitoring APIs.
3. Dashboard displays resource usage graphs.
4. Anomaly detection checks unusual resource usage.
5. Email notifications are sent when alerts are triggered.
6. Docker runs the application in a container.
7. Jenkins automates the build and deployment process.

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Monitoring dashboard |
| `/health` | Application health status |
| `/metrics` | CPU and RAM metrics |
| `/alerts` | Recent anomaly alerts |
| `/test-email` | Test email notification |
| `/test-alert` | Simulate CPU alert |

## Dashboard Screenshots

### CloudSentry AI Dashboard

![CloudSentry Dashboard](docs/dashboard.png)

### Anomaly Alerts

![CloudSentry Alerts](docs/alerts.png)

## Docker Setup

Build Docker image:

```bash
docker build -t cloudsentry-ai .
```

Run Docker container:

```bash
docker run -d -p 5000:5000 --name cloudsentry-container cloudsentry-ai
```

Open dashboard:

```text
http://localhost:5000
```

## Jenkins CI/CD

The Jenkins pipeline automates:

1. Fetching source code from GitHub.
2. Building the Docker image.
3. Deploying the application container.
4. Performing application health checks.

## Testing

- Application health endpoint tested successfully.
- CPU and RAM metrics returned successfully.
- Multiple metrics requests returned HTTP 200.
- Manual email notification tested successfully.
- Simulated CPU alert tested successfully.
- Gmail alert notification received successfully.

**Note:** The CPU alert test uses simulated 85% CPU usage. It does not represent an actual CPU threshold crossing.

## Security

- Sensitive credentials are excluded using `.gitignore`.
- Gmail OAuth credentials are not committed to GitHub.
- Docker build excludes sensitive credential files.

## Future Improvements

- Production-ready WSGI server.
- Improved anomaly detection.
- Cloud deployment.
- Monitoring history persistence.
- Advanced alert management.

## Author

CloudSentry AI Project

GitHub Repository:

https://github.com/patle12/CloudSentry-AI

## System Architecture

```mermaid
flowchart TD
    A[GitHub Repository] --> B[Jenkins CI/CD]
    B --> C[Docker Image Build]
    C --> D[Docker Container]
    D --> E[Flask Application]
    E --> F[CPU and RAM Monitoring]
    F --> G[Anomaly Detection]
    G --> H[Threshold Alert]
    H --> I[Gmail Notification]
    E --> J[Web Dashboard]
    F --> J
```


