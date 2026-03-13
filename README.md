# 🐱🐶 Cats vs Dogs CNN Image Classifier

A comprehensive deep learning project demonstrating CNN-based image classification with both web and API interfaces.

## 📋 Project Overview

This project implements a **Convolutional Neural Network (CNN)** to classify images as cats or dogs. It includes:
- ✅ CNN model training with data augmentation
- ✅ Streamlit web application for interactive predictions
- ✅ Flask REST API for programmatic access
- ✅ Utility scripts for batch predictions
- ✅ Comprehensive documentation

## 🎯 Real-World Applications

### 1. **Retail & E-Commerce**
- Product classification and categorization
- Fashion item detection
- Automated inventory management

### 2. **Healthcare**
- Medical image analysis (X-rays, CT scans, MRI)
- Disease detection and diagnosis
- Tumor classification

### 3. **Security & Surveillance**
- Facial recognition systems
- Animal detection and tracking
- Intruder detection systems

### 4. **Agriculture**
- Crop disease detection
- Pest identification
- Yield prediction and monitoring

## 🏗️ Project Structure

```
CNN mode/
├── train_model.py          # Model training script
├── predict.py              # Standalone prediction utility
├── requirements.txt        # Python dependencies
├── README.md              # This file
│
├── data/                  # Data directory
│   ├── cats/             # Cat images
│   └── dogs/             # Dog images
│
├── models/               # Trained models
│   ├── cnn_model.h5     # Trained model
│   └── training_history.png
│
└── app/                  # Web applications
    ├── streamlit_app.py  # Streamlit interface
    └── flask_app.py      # Flask REST API
```

## 🔧 Installation

### Step 1: Clone/Setup Repository
```bash
cd "c:\Users\venkat koushik\OneDrive\Desktop\CNN mode"
```

### Step 2: Create Virtual Environment
```bash
python -m venv .venv
.venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

## 🚀 Quick Start

### Option 1: Train the Model

```bash
python train_model.py
```

This will:
- Download the Microsoft Cats vs Dogs dataset (or create sample data)
- Build and train the CNN model
- Save the trained model to `models/cnn_model.h5`
- Generate training history plots

**Expected Output:**
```
============================================================
CNN MODEL TRAINING - CATS VS DOGS CLASSIFICATION
============================================================

[Step 1] Downloading Microsoft Cats vs Dogs dataset...
✓ Dataset prepared
[Step 2] Building CNN Model...
[Step 3] Training CNN Model...
Epoch 1/20
[Step 4] Saving trained model...
✓ Model saved to models/cnn_model.h5
============================================================
```

### Option 2: Run Streamlit Web App

```bash
streamlit run app/streamlit_app.py
```

Then open: `http://localhost:8501`

**Features:**
- 📤 Drag-and-drop image upload
- 🎯 Real-time predictions
- 📊 Confidence visualization
- 📚 Project information page

### Option 3: Run Flask REST API

```bash
python app/flask_app.py
```

Then open: `http://localhost:5000`

**Features:**
- 🌐 Web interface for predictions
- 📡 REST API endpoints
- 📚 Interactive documentation
- 🔧 Easy integration with other apps

### Option 4: Batch Predictions

```bash
python predict.py --batch ./data/cats/
python predict.py --image test_image.jpg
```

## 🧠 Model Architecture

```
Input Layer (150x150x3)
    ↓
Conv2D (32 filters, 3x3) → ReLU → MaxPool → Dropout(0.25)
    ↓
Conv2D (64 filters, 3x3) → ReLU → MaxPool → Dropout(0.25)
    ↓
Conv2D (128 filters, 3x3) → ReLU → MaxPool → Dropout(0.25)
    ↓
Conv2D (128 filters, 3x3) → ReLU → MaxPool → Dropout(0.25)
    ↓
Flatten → Dense(512) → ReLU → Dropout(0.5)
    ↓
Dense(1) → Sigmoid
    ↓
Output: Probability (0-1)
```

## 📊 Training Details

| Parameter | Value |
|-----------|-------|
| **Optimizer** | Adam |
| **Loss Function** | Binary Crossentropy |
| **Metric** | Accuracy |
| **Input Size** | 150×150 pixels |
| **Batch Size** | 32 |
| **Epochs** | 20 |
| **Data Augmentation** | Yes (rotation, zoom, flip) |

## 🔌 REST API Endpoints

### 1. Predict (File Upload)
```bash
curl -X POST -F "file=@image.jpg" http://localhost:5000/api/predict
```

**Response:**
```json
{
  "success": true,
  "prediction": {
    "label": "Dog",
    "confidence": 95.45,
    "raw_score": 0.9545
  }
}
```

### 2. Health Check
```bash
curl http://localhost:5000/api/health
```

### 3. Model Information
```bash
curl http://localhost:5000/api/model-info
```

### 4. Predict (Base64)
```bash
curl -X POST -H "Content-Type: application/json" \
  -d '{"image":"base64_encoded_image"}' \
  http://localhost:5000/api/predict-base64
```

## 📈 Performance Metrics

After training, the model achieves:
- **Accuracy**: ~90%+ on test dataset
- **Inference Time**: <200ms per image
- **Model Size**: ~50MB

*Note: Actual metrics depend on dataset size and hardware*

## 🛠️ Usage Examples

### Python Script
```python
from tensorflow import keras
from PIL import Image
import numpy as np

# Load model
model = keras.models.load_model('models/cnn_model.h5')

# Prepare image
img = Image.open('cat.jpg').resize((150, 150))
img_array = np.array(img) / 255.0
img_array = np.expand_dims(img_array, axis=0)

# Predict
prediction = model.predict(img_array)[0][0]
label = "Dog" if prediction > 0.5 else "Cat"
confidence = prediction * 100 if prediction > 0.5 else (1-prediction) * 100

print(f"Label: {label}, Confidence: {confidence:.2f}%")
```

### Command Line
```bash
# Single image
python predict.py --image path/to/image.jpg

# Batch processing
python predict.py --batch path/to/images/
```

### Web Interface
1. Open Streamlit: `streamlit run app/streamlit_app.py`
2. Upload image in "Predict" tab
3. View results with confidence scores

## 🎓 Key Concepts

### Convolutional Neural Networks (CNN)
- **Conv2D**: Extract features from images
- **MaxPooling**: Reduce dimensionality
- **Dropout**: Prevent overfitting
- **Flatten + Dense**: Classification

### Data Augmentation
- Rotation, zoom, shift, flip
- Prevents overfitting
- Improves model generalization

### Binary Classification
- Output: Single neuron with sigmoid activation
- Output range: 0-1
- Cat: 0-0.5, Dog: 0.5-1.0

## 🐛 Troubleshooting

### Issue: Model not found
**Solution:** Run `python train_model.py` first

### Issue: Out of Memory
**Solution:** Reduce batch size in `train_model.py`

### Issue: Low accuracy
**Solution:** 
- Increase epochs
- Add more training data
- Adjust learning rate

### Issue: Streamlit not working
**Solution:** 
```bash
pip install --upgrade streamlit
streamlit run app/streamlit_app.py
```

## 📦 Dependencies

- **TensorFlow/Keras**: Deep learning framework
- **NumPy**: Numerical computing
- **PIL/Pillow**: Image processing
- **Scikit-learn**: Machine learning utilities
- **Matplotlib**: Visualization
- **Streamlit**: Web app framework
- **Flask**: REST API framework
- **OpenCV**: Computer vision

## 🚀 Future Enhancements

- [ ] Multi-class classification (5+ animals)
- [ ] Transfer learning (VGG16, ResNet50)
- [ ] Model optimization (quantization, pruning)
- [ ] Cloud deployment (AWS, GCP, Azure)
- [ ] Mobile app (React Native, Flutter)
- [ ] Explainable AI (LIME, SHAP)
- [ ] Real-time video classification
- [ ] Model ensemble techniques

## 📝 File Descriptions

| File | Purpose |
|------|---------|
| `train_model.py` | Download data, build, and train CNN model |
| `predict.py` | Standalone prediction script (single/batch) |
| `app/streamlit_app.py` | Interactive Streamlit web application |
| `app/flask_app.py` | Flask REST API server |
| `requirements.txt` | Python package dependencies |

## 📚 Resources

- [TensorFlow Documentation](https://www.tensorflow.org/)
- [Keras API Reference](https://keras.io/)
- [Streamlit Docs](https://docs.streamlit.io/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [CNN Guide](https://en.wikipedia.org/wiki/Convolutional_neural_network)

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Created as a comprehensive demonstration of CNN image classification with production-ready deployment options.

## 🙏 Acknowledgments

- Microsoft for the Cats vs Dogs dataset
- TensorFlow/Keras team
- Streamlit and Flask communities

---

**Last Updated:** March 2026

For questions or issues, feel free to reach out or check the documentation in the code files.
