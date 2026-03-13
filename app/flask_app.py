"""
Flask REST API for Cats vs Dogs Classification
"""

from flask import Flask, request, jsonify, render_template_string
import tensorflow as tf
from tensorflow import keras 
import numpy as np
from PIL import Image
import io
import base64
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create uploads directory
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Load model
MODEL_PATH = "models/cnn_model.h5"
model = None

def load_model_on_startup():
    global model
    try:
        if os.path.exists(MODEL_PATH):
            model = keras.models.load_model(MODEL_PATH)
            print(f"✓ Model loaded successfully from {MODEL_PATH}")
        else:
            print(f"❌ Model not found at {MODEL_PATH}")
            print("Please run train_model.py first to create the model.")
    except Exception as e:
        print(f"❌ Error loading model: {e}")

# Preprocess image
def preprocess_image(image):
    img = image.resize((150, 150))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

# Make prediction
def predict_image(image_array):
    if model is None:
        return None, "Model not loaded"
    
    try:
        prediction = model.predict(image_array, verbose=0)[0][0]
        
        if prediction > 0.5:
            label = "Dog"
            confidence = prediction * 100
        else:
            label = "Cat"
            confidence = (1 - prediction) * 100
        
        return {
            "label": label,
            "confidence": float(confidence),
            "raw_score": float(prediction)
        }, None
    except Exception as e:
        return None, str(e)

# HTML template for homepage
HOMEPAGE_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Cats vs Dogs Classifier API</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
        }
        .container {
            background: white;
            border-radius: 10px;
            padding: 30px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.3);
        }
        h1 {
            color: #667eea;
            text-align: center;
            margin-bottom: 30px;
        }
        .upload-section {
            background: #f8f9fa;
            padding: 30px;
            border-radius: 8px;
            text-align: center;
            margin-bottom: 20px;
        }
        input[type="file"] {
            padding: 10px;
            margin: 10px 0;
        }
        button {
            background: #667eea;
            color: white;
            padding: 10px 30px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
        }
        button:hover {
            background: #764ba2;
        }
        .result {
            margin-top: 20px;
            padding: 20px;
            background: #e8f5e9;
            border-radius: 8px;
            display: none;
        }
        .result.show {
            display: block;
        }
        .result.error {
            background: #ffebee;
            color: #c62828;
        }
        .api-docs {
            margin-top: 40px;
            padding-top: 20px;
            border-top: 2px solid #ddd;
        }
        .endpoint {
            background: #f5f5f5;
            padding: 15px;
            border-radius: 5px;
            margin: 10px 0;
        }
        code {
            background: #ececec;
            padding: 2px 5px;
            border-radius: 3px;
        }
        .info-box {
            background: #e3f2fd;
            padding: 15px;
            border-left: 4px solid #667eea;
            margin: 15px 0;
            border-radius: 4px;
        }
        img {
            max-width: 200px;
            margin: 10px 0;
            border-radius: 5px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🐱🐶 Cats vs Dogs Classifier API</h1>
        
        <div class="upload-section">
            <h2>Upload Image for Classification</h2>
            <form id="uploadForm" enctype="multipart/form-data">
                <input type="file" id="imageInput" accept="image/*" required>
                <br>
                <button type="submit">Predict</button>
            </form>
            <div id="result" class="result"></div>
            <div id="preview"></div>
        </div>
        
        <div class="api-docs">
            <h2>📚 API Documentation</h2>
            
            <div class="info-box">
                <strong>Base URL:</strong> http://localhost:5000
            </div>
            
            <h3>Endpoint: Predict (POST)</h3>
            <div class="endpoint">
                <strong>URL:</strong> <code>/api/predict</code><br>
                <strong>Method:</strong> POST<br>
                <strong>Content-Type:</strong> multipart/form-data<br>
                <br>
                <strong>Request:</strong><br>
                <code>curl -X POST -F "file=@image.jpg" http://localhost:5000/api/predict</code>
                <br><br>
                <strong>Response:</strong>
                <pre>{
  "success": true,
  "prediction": {
    "label": "Dog",
    "confidence": 95.45,
    "raw_score": 0.9545
  }
}</pre>
            </div>
            
            <h3>Endpoint: Health Check (GET)</h3>
            <div class="endpoint">
                <strong>URL:</strong> <code>/api/health</code><br>
                <strong>Method:</strong> GET<br>
                <br>
                <strong>Response:</strong>
                <pre>{
  "status": "healthy",
  "model_loaded": true,
  "api_version": "1.0"
}</pre>
            </div>
            
            <h3>Endpoint: Model Info (GET)</h3>
            <div class="endpoint">
                <strong>URL:</strong> <code>/api/model-info</code><br>
                <strong>Method:</strong> GET<br>
                <br>
                <strong>Response:</strong>
                <pre>{
  "model_name": "CNN Classifier",
  "input_size": [150, 150, 3],
  "output_classes": ["Cat", "Dog"],
  "framework": "TensorFlow/Keras"
}</pre>
            </div>
        </div>
    </div>
    
    <script>
        document.getElementById('uploadForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const fileInput = document.getElementById('imageInput');
            const file = fileInput.files[0];
            const resultDiv = document.getElementById('result');
            const previewDiv = document.getElementById('preview');
            
            if (!file) {
                resultDiv.textContent = 'Please select an image';
                resultDiv.className = 'result show error';
                return;
            }
            
            // Show preview
            const reader = new FileReader();
            reader.onload = (e) => {
                previewDiv.innerHTML = `<img src="${e.target.result}" alt="Preview">`;
            };
            reader.readAsDataURL(file);
            
            // Upload and predict
            const formData = new FormData();
            formData.append('file', file);
            
            try {
                resultDiv.textContent = 'Processing...';
                resultDiv.className = 'result show';
                
                const response = await fetch('/api/predict', {
                    method: 'POST',
                    body: formData
                });
                
                const data = await response.json();
                
                if (data.success) {
                    const pred = data.prediction;
                    resultDiv.innerHTML = `
                        <h3>✅ Prediction Result</h3>
                        <p><strong>Label:</strong> ${pred.label}</p>
                        <p><strong>Confidence:</strong> ${pred.confidence.toFixed(2)}%</p>
                        <div style="width: 100%; background: #ddd; border-radius: 5px; height: 30px; overflow: hidden;">
                            <div style="width: ${pred.confidence}%; background: #4caf50; height: 100%; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold;">
                                ${pred.confidence.toFixed(1)}%
                            </div>
                        </div>
                    `;
                    resultDiv.className = 'result show';
                } else {
                    resultDiv.textContent = `Error: ${data.error}`;
                    resultDiv.className = 'result show error';
                }
            } catch (error) {
                resultDiv.textContent = `Error: ${error.message}`;
                resultDiv.className = 'result show error';
            }
        });
    </script>
</body>
</html>
"""

# Routes
@app.route('/')
def home():
    return render_template_string(HOMEPAGE_TEMPLATE)

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "model_loaded": model is not None,
        "api_version": "1.0"
    })

@app.route('/api/model-info', methods=['GET'])
def model_info():
    """Get model information"""
    return jsonify({
        "model_name": "CNN Cats vs Dogs Classifier",
        "input_size": [150, 150, 3],
        "output_classes": ["Cat", "Dog"],
        "framework": "TensorFlow/Keras",
        "model_loaded": model is not None
    })

@app.route('/api/predict', methods=['POST'])
def predict():
    """Main prediction endpoint"""
    
    if model is None:
        return jsonify({
            "success": False,
            "error": "Model not loaded. Please train the model first."
        }), 503
    
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({
                "success": False,
                "error": "No file provided"
            }), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({
                "success": False,
                "error": "No file selected"
            }), 400
        
        # Process image
        img = Image.open(io.BytesIO(file.read()))
        
        # Handle different image modes
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Preprocess and predict
        img_array = preprocess_image(img)
        result, error = predict_image(img_array)
        
        if error:
            return jsonify({
                "success": False,
                "error": error
            }), 500
        
        return jsonify({
            "success": True,
            "prediction": result
        })
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/predict-base64', methods=['POST'])
def predict_base64():
    """Prediction endpoint for base64 encoded images"""
    
    if model is None:
        return jsonify({
            "success": False,
            "error": "Model not loaded"
        }), 503
    
    try:
        data = request.get_json()
        
        if 'image' not in data:
            return jsonify({
                "success": False,
                "error": "No image data provided"
            }), 400
        
        # Decode base64 image
        image_data = base64.b64decode(data['image'])
        img = Image.open(io.BytesIO(image_data))
        
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Preprocess and predict
        img_array = preprocess_image(img)
        result, error = predict_image(img_array)
        
        if error:
            return jsonify({
                "success": False,
                "error": error
            }), 500
        
        return jsonify({
            "success": True,
            "prediction": result
        })
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.errorhandler(413)
def too_large(e):
    return jsonify({
        "success": False,
        "error": "File is too large. Maximum size is 16MB."
    }), 413

if __name__ == '__main__':
    print("=" * 60)
    print("FLASK API - CATS VS DOGS CLASSIFIER")
    print("=" * 60)
    load_model_on_startup()
    print("\n✓ Flask server starting...")
    print("📍 Access the app at: http://localhost:5000")
    print("📚 API Documentation at: http://localhost:5000/")
    print("\nEndpoints:")
    print("  GET  /api/health      - Health check")
    print("  GET  /api/model-info  - Model information")
    print("  POST /api/predict     - Predict from image file")
    print("  POST /api/predict-base64 - Predict from base64 image")
    print("\n" + "=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
