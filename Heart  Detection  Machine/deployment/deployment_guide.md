# Deployment Guide

## Local Deployment

### Using Python
```bash
# Install dependencies
pip install -r requirements.txt

# Setup project
python main.py --setup

# Train model
python main.py --train

# Run API
python api/api.py

# Run Web App (in another terminal)
streamlit run app/app.py
```

## Docker Deployment

### Build Docker Image
```bash
docker build -t heart-detection:latest -f deployment/Dockerfile .
```

### Run Docker Container
```bash
docker run -p 5000:5000 --name heart-detection heart-detection:latest
```

### Access Application
- API: http://localhost:5000
- Health Check: http://localhost:5000/health

## Cloud Deployment

### AWS EC2
1. Launch EC2 instance (Ubuntu 20.04)
2. SSH into instance
3. Clone repository
4. Install Docker
5. Build and run Docker container

### Heroku
```bash
# Install Heroku CLI
# Login to Heroku
heroku login

# Create app
heroku create heart-detection-app

# Add buildpack
heroku buildpacks:add heroku/python

# Deploy
git push heroku main
```

### Google Cloud Run
```bash
# Build image
gcloud builds submit --tag gcr.io/PROJECT_ID/heart-detection

# Deploy
gcloud run deploy heart-detection \
  --image gcr.io/PROJECT_ID/heart-detection \
  --platform managed
```

## Environment Variables
```bash
ENVIRONMENT=production
API_HOST=0.0.0.0
API_PORT=5000
LOG_LEVEL=WARNING
```

## Database Setup (Optional)
For production, consider adding:
- PostgreSQL for data storage
- Redis for caching
- MongoDB for logs

## Scaling
- Use load balancer (AWS ELB, GCP Load Balancer)
- Run multiple API instances
- Use container orchestration (Kubernetes)

## Monitoring and Logging
- CloudWatch/Stackdriver for logs
- Prometheus for metrics
- Grafana for visualization
- New Relic for APM

## Backup and Recovery
- Regular database backups
- Model version control
- Data snapshots
