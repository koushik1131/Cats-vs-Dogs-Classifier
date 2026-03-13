"""
Quick test script to verify the model and environment setup
"""

import os
import sys
import numpy as np

print("\n" + "=" * 60)
print("ENVIRONMENT & MODEL VERIFICATION")
print("=" * 60 + "\n")

# Check Python version
print("✓ Python Version:")
print(f"  {sys.version.split()[0]}\n")

# Check TensorFlow
try:
    import tensorflow as tf
    print("✓ TensorFlow:")
    print(f"  Version: {tf.__version__}\n")
except ImportError:
    print("✗ TensorFlow not installed\n")   
    sys.exit(1)

# Check Keras
try:
    from tensorflow import keras
    print("✓ Keras:")
    print(f"  Integrated with TensorFlow\n")
except ImportError:
    print("✗ Keras not installed\n")
    sys.exit(1)

# Check other dependencies
dependencies = {
    'numpy': 'NumPy',
    'PIL': 'Pillow',
    'cv2': 'OpenCV',
    'sklearn': 'Scikit-learn',
    'matplotlib': 'Matplotlib',
    'streamlit': 'Streamlit',
    'flask': 'Flask'
}

print("✓ Dependencies:")
for module, name in dependencies.items():
    try:
        __import__(module)
        print(f"  ✓ {name}")
    except ImportError:
        print(f"  ✗ {name} (NOT INSTALLED)")

# Check model file
print("\n✓ Model Files:")
model_path = "models/cnn_model.h5"
if os.path.exists(model_path):
    size_mb = os.path.getsize(model_path) / (1024 * 1024)
    print(f"  ✓ {model_path} ({size_mb:.2f} MB)")
else:
    print(f"  ✗ {model_path} (NOT FOUND)")

# Check data directory
print("\n✓ Data Directory:")
if os.path.exists("data/cats_dogs"):
    cats = len(os.listdir("data/cats_dogs/cats")) if os.path.exists("data/cats_dogs/cats") else 0
    dogs = len(os.listdir("data/cats_dogs/dogs")) if os.path.exists("data/cats_dogs/dogs") else 0
    print(f"  ✓ Found {cats} cats, {dogs} dogs")
else:
    print(f"  ✗ Data directory not found")

# Test model loading
print("\n✓ Model Loading Test:")
try:
    model = keras.models.load_model(model_path)
    print(f"  ✓ Model loaded successfully")
    print(f"  ✓ Model parameters: {model.count_params():,}")
    
    # Test prediction
    print("\n✓ Prediction Test:")
    test_input = np.random.rand(1, 150, 150, 3).astype(np.float32)
    prediction = model.predict(test_input, verbose=0)
    print(f"  ✓ Sample prediction: {prediction[0][0]:.4f}")
    print(f"  ✓ Prediction shape: {prediction.shape}")
    
except Exception as e:
    print(f"  ✗ Error loading model: {e}")

# Summary
print("\n" + "=" * 60)
print("SETUP VERIFICATION COMPLETE!")
print("=" * 60)
print("\nYou can now run:")
print("  1. streamlit run app/streamlit_app.py")
print("  2. python app/flask_app.py")
print("  3. python predict.py --image <image_path>")
print("\n" + "=" * 60 + "\n")
