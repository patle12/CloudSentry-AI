# CloudSentry AI

**AI-Powered Cloud Monitoring and Anomaly Detection Platform**

CloudSentry AI is a Python-based monitoring application that tracks CPU and RAM usage, detects unusual resource patterns, records alerts, and sends email notifications using the Gmail API.

## Features

- Real-time CPU monitoring
- Real-time RAM monitoring
- Statistical anomaly detection
- CPU and RAM threshold alerts
- Alert history tracking
- Gmail API email notifications
- Docker containerization
- Jenkins CI/CD pipeline
- GitHub source code integration
- Flask REST API

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Flask | Backend and REST API |
| psutil | CPU and RAM monitoring |
| Docker | Containerization |
| Jenkins | CI/CD automation |
| GitHub | Source code management |
| Gmail API | Email notifications |

## Project Architecture

```text
Developer
   |
   v
GitHub Repository
   |
   v
Jenkins CI/CD Pipeline
   |
   v
Docker Image Build
   |
   v
CloudSentry AI Container
   |
   v
Flask Monitoring API
   |
   +------ CPU Monitoring
   |
   +------ RAM Monitoring
   |
   +------ Anomaly Detection
   |
   +------ Alert History
   |
   v
Gmail API Notifications
```

## Project Structure

```text
CloudSentry-AI/
|
+-- ai-engine/
+-- application/
|   +-- app.py
|
+-- backend/
+-- docs/
+-- Dockerfile
+-- docker-compose.yml
+-- Jenkinsfile
+-- requirements.txt
+-- README.md
+-- .gitignore
+-- .dockerignore
```

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Monitoring dashboard |
| `/health` | GET | API health check |
| `/metrics` | GET | CPU and RAM metrics |
| `/alerts` | GET | Alert history |
| `/test-email` | POST | Manual email test |
| `/test-alert` | POST | Simulated automatic alert test |

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/patle12/CloudSentry-AI.git
cd CloudSentry-AI
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Gmail API

Configure Gmail OAuth credentials securely using environment variables and a valid OAuth token.

Never commit `.env`, `credentials.json`, or `token.json` to GitHub.

### 4. Run the application

```bash
python application/app.py
```

Open:

```text
http://localhost:5000
```

## Docker Deployment

Build the Docker image:

```bash
docker build -t cloudsentry-ai:jenkins .
```

The application can be deployed locally using Docker on port 5001.

## Jenkins CI/CD

The Jenkins pipeline performs:

1. GitHub source code checkout.
2. Docker image build.
3. Existing application health check.
4. Docker application deployment.
5. Deployment health verification.

## Testing Results

The following tests have been performed in the local environment:

- Flask health endpoint returned healthy.
- CPU and RAM metrics returned successfully.
- Ten consecutive monitoring requests completed successfully.
- Simulated CPU alert was recorded.
- Gmail automatic alert test email was received.
- Docker deployment health check passed.
- Jenkins Build #14 completed successfully.

**Note:** Real CPU/RAM threshold crossing at 80% has not yet been verified.

## Cost

The current demonstration uses local Docker and Jenkins. No AWS EC2 resources were created through Terraform.

## Security

- Keep OAuth credentials private.
- Do not expose Gmail tokens or environment secrets.
- Use restricted access for production deployments.
- Replace Flask development server with a production WSGI server before production use.

## Author

**CloudSentry AI Project**

GitHub Repository:  
https://github.com/patle12/CloudSentry-AI
