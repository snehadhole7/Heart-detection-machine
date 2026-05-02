# Quick Start Guide

## Getting Started in 5 Minutes

### 1. Installation
```bash
# Clone/navigate to project directory
cd Heart_Detection_System

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Setup Project
```bash
python main.py --setup
```
This will:
- Create necessary directories
- Generate sample data
- Prepare the project for training

### 3. Train Model
```bash
python main.py --train
```
This will:
- Load and preprocess data
- Train the Random Forest model
- Evaluate performance
- Save the trained model

### 4. Run Web App
```bash
streamlit run app/app.py
```
Visit `http://localhost:8501` in your browser

### 5. Run API
```bash
python api/api.py
```
API will be available at `http://localhost:5000`

## Using the Web App

1. Fill in patient health information
2. Click "Make Prediction"
3. View results with confidence level

## Using the API

### Make a Prediction
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "age": 50,
    "sex": 1,
    "cp": 0,
    "trestbps": 120,
    "chol": 240,
    "fbs": 0,
    "restecg": 0,
    "thalach": 150,
    "exang": 0,
    "oldpeak": 1.5,
    "slope": 1,
    "ca": 0,
    "thal": 2
  }'
```

### Check API Health
```bash
curl http://localhost:5000/health
```

## Running Jupyter Notebooks

```bash
jupyter notebook notebooks/01_data_analysis.ipynb
jupyter notebook notebooks/02_model_experiments.ipynb
jupyter notebook notebooks/visualization.ipynb
```

## Running Tests

```bash
python -m pytest tests/ -v
# or
python -m unittest discover tests/
```

## Docker Deployment

### Build Image
```bash
docker build -t heart-detection .
```

### Run Container
```bash
docker run -p 5000:5000 heart-detection
```

### Using Docker Compose
```bash
docker-compose up
```

## Project Structure Quick Reference

```
src/
  ├── config/          # Configuration
  ├── data/            # Data loading and preprocessing
  ├── models/          # Model training and prediction
  ├── utils/           # Utilities
  └── visualization/   # Plotting

app/                   # Streamlit web interface
api/                   # Flask REST API
notebooks/             # Jupyter notebooks
tests/                 # Unit tests
deployment/            # Docker files
```

## Common Commands

| Command | Purpose |
|---------|---------|
| `python main.py --setup` | Setup project |
| `python main.py --train` | Train model |
| `python main.py --predict` | Make predictions |
| `python main.py --app` | Run web app |
| `python main.py --api` | Run API |
| `python main.py --all` | Run all steps |
| `pytest tests/` | Run unit tests |

## Troubleshooting

### Model not found
- Run `python main.py --train` to train the model first

### Port already in use
- API: `python api/api.py --port 5001`
- App: `streamlit run app/app.py --server.port 8502`

### Module import errors
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt` again

## Next Steps

1. Explore the notebooks for data analysis and model training
2. Try the web app interface for interactive predictions
3. Integrate the API with your applications
4. Customize the model and features in `src/config/config.py`

## Support

For issues or questions:
1. Check the README.md for detailed documentation
2. Review the deployment guide for production setup
3. Check logs in `logs/` directory

Happy predicting! ❤️
