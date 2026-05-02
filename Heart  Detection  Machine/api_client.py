"""
API Client Example
"""
import requests
import json

class HeartDetectionAPIClient:
    """Client for Heart Detection API"""
    
    def __init__(self, base_url='http://localhost:5000'):
        """Initialize client"""
        self.base_url = base_url
    
    def health(self):
        """Check API health"""
        response = requests.get(f'{self.base_url}/health')
        return response.json()
    
    def predict(self, data):
        """Make single prediction"""
        response = requests.post(
            f'{self.base_url}/predict',
            json=data,
            headers={'Content-Type': 'application/json'}
        )
        return response.json()
    
    def predict_batch(self, samples):
        """Make batch predictions"""
        response = requests.post(
            f'{self.base_url}/predict-batch',
            json={'samples': samples},
            headers={'Content-Type': 'application/json'}
        )
        return response.json()
    
    def explain(self, data):
        """Explain prediction"""
        response = requests.post(
            f'{self.base_url}/explain',
            json=data,
            headers={'Content-Type': 'application/json'}
        )
        return response.json()


# Example usage
if __name__ == '__main__':
    # Create client
    client = HeartDetectionAPIClient()
    
    # Check health
    print("Health Check:")
    print(client.health())
    print()
    
    # Sample patient data
    sample_data = {
        'age': 50,
        'sex': 1,
        'cp': 0,
        'trestbps': 120,
        'chol': 240,
        'fbs': 0,
        'restecg': 0,
        'thalach': 150,
        'exang': 0,
        'oldpeak': 1.5,
        'slope': 1,
        'ca': 0,
        'thal': 2
    }
    
    # Make prediction
    print("Single Prediction:")
    try:
        result = client.predict(sample_data)
        print(json.dumps(result, indent=2))
    except Exception as e:
        print(f"Error: {e}")
