FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy Flask application
COPY application/ ./application/

# Copy automated test files
COPY tests/ ./tests/

EXPOSE 5000

CMD ["python", "application/app.py"]