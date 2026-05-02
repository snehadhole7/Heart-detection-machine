"""
Flask API for Heart Disease Detection
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.config.config import CONFIG
from src.models.predict import ModelPredictor
from src.utils.logger import setup_logger

# Setup logging
logger = setup_logger(__name__)

# Create Flask app
app = Flask(__name__)
CORS(app)

# Initialize predictor
predictor = ModelPredictor()

# Health check endpoint
@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'Heart Disease Detection API is running'
    }), 200

# Prediction endpoint
@app.route('/predict', methods=['POST'])
def predict():
    """
    Predict heart disease
    Expected JSON format:
    {
        "age": 50,
        "sex": 1,
        "cp": 0,
        ...
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Make prediction
        result = predictor.predict_single(data)
        
        if result is None:
            return jsonify({'error': 'Prediction failed'}), 500
        
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error in prediction endpoint: {e}")
        return jsonify({'error': str(e)}), 500

# Batch prediction endpoint
@app.route('/predict-batch', methods=['POST'])
def predict_batch():
    """
    Batch prediction endpoint
    Expected JSON format:
    {
        "samples": [
            {"age": 50, "sex": 1, ...},
            {"age": 45, "sex": 0, ...}
        ]
    }
    """
    try:
        data = request.get_json()
        
        if not data or 'samples' not in data:
            return jsonify({'error': 'No samples provided'}), 400
        
        samples = data['samples']
        
        # Make batch predictions
        results_df = predictor.predict_batch(samples)
        
        if results_df is None:
            return jsonify({'error': 'Batch prediction failed'}), 500
        
        return jsonify({
            'predictions': results_df.to_dict('records')
        }), 200
    
    except Exception as e:
        logger.error(f"Error in batch prediction endpoint: {e}")
        return jsonify({'error': str(e)}), 500

# Explain prediction endpoint
@app.route('/explain', methods=['POST'])
def explain():
    """
    Explain prediction
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Explain prediction
        explanation = predictor.explain_prediction(data)
        
        if explanation is None:
            return jsonify({'error': 'Explanation failed'}), 500
        
        return jsonify(explanation), 200
    
    except Exception as e:
        logger.error(f"Error in explain endpoint: {e}")
        return jsonify({'error': str(e)}), 500

# Error handlers
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    logger.info(f"Starting API on {CONFIG.API_HOST}:{CONFIG.API_PORT}")
    app.run(
        host=CONFIG.API_HOST,
        port=CONFIG.API_PORT,
        debug=CONFIG.API_DEBUG
    )
