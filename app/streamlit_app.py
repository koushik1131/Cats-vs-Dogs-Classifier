"""
Streamlit Web App for Cats vs Dogs Classification
Upload an image and get AI predictions
"""

import streamlit as st
import tensorflow as tf
from tensorflow import keras
from PIL import Image
import numpy as np
import os
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Cats vs Dogs Classifier",
    page_icon="🐱🐶",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stTitle {
        color: #1f77b4;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("📊 Navigation")
    page = st.radio("Select Page:", ["Home", "Predict", "About"])

# Load model
@st.cache_resource
def load_model():
    try:
        model_path = "models/cnn_model.h5"
        if os.path.exists(model_path):
            return keras.models.load_model(model_path)
        else:
            st.error("❌ Model not found! Please run train_model.py first.")
            return None
    except Exception as e:
        st.error(f"❌ Error loading model: {e}")
        return None

# Preprocess image
def preprocess_image(image):
    img = image.resize((150, 150))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

# Make prediction
def predict_image(model, image_array):
    prediction = model.predict(image_array, verbose=0)[0][0]
    return prediction

# HOME PAGE
if page == "Home":
    st.markdown("<h1 style='text-align: center; color: #1f77b4;'>🐱🐶 Cats vs Dogs Classifier</h1>", 
                unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #666;'>AI-Powered Image Classification</h3>", 
                unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image("https://via.placeholder.com/400x300?text=CNN+Image+Classifier", 
                caption="Advanced Deep Learning Model")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.info("""
        ### 🎯 Features
        - **Fast Processing**: Real-time predictions
        - **High Accuracy**: CNN-based deep learning model
        - **Easy to Use**: Simple drag-and-drop interface
        - **Secure**: Images processed locally
        """)
    
    with col2:
        st.warning("""
        ### 📋 How to Use
        1. Go to the **Predict** tab
        2. Upload an image of a cat or dog
        3. Click the predict button
        4. View detailed results and confidence scores
        """)
    
    st.markdown("---")
    st.markdown("""
    ### 🔬 Technical Details
    - **Model Architecture**: Convolutional Neural Network (CNN)
    - **Input Size**: 150x150 pixels
    - **Output**: Binary Classification (Cat or Dog)
    - **Framework**: TensorFlow/Keras
    
    ### 💡 Real-World Applications
    - 🛍️ **Retail**: Fashion item detection
    - 🏥 **Healthcare**: Medical image analysis (X-rays)
    - 🔐 **Security**: Face/animal recognition
    - 📱 **Mobile Apps**: Image filtering and categorization
    """)

# PREDICT PAGE
elif page == "Predict":
    st.markdown("<h1 style='text-align: center;'>🔍 Image Prediction</h1>", 
                unsafe_allow_html=True)
    
    model = load_model()
    
    if model is not None:
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("📤 Upload Image")
            uploaded_file = st.file_uploader(
                "Choose an image of a cat or dog",
                type=["jpg", "jpeg", "png", "gif", "bmp"]
            )
        
        with col2:
            st.subheader("📷 Sample Images")
            st.info("Use high-quality images for best results!")
        
        if uploaded_file is not None:
            # Display uploaded image
            image = Image.open(uploaded_file)
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.image(image, caption="Uploaded Image", use_column_width=True)
            
            # Make prediction
            with col2:
                if st.button("🎯 Predict", use_container_width=True):
                    with st.spinner("🔄 Analyzing image..."):
                        # Preprocess and predict
                        img_array = preprocess_image(image)
                        confidence = predict_image(model, img_array)
                        
                        # Display results
                        st.success("✅ Prediction Complete!")
                        
                        # Determine prediction
                        if confidence > 0.5:
                            prediction = "🐶 DOG"
                            confidence_pct = confidence * 100
                        else:
                            prediction = "🐱 CAT"
                            confidence_pct = (1 - confidence) * 100
                        
                        # Show prediction with styling
                        st.markdown(f"""
                        <div style='background-color: #d4edda; padding: 20px; border-radius: 10px; text-align: center;'>
                            <h2 style='color: #155724; margin: 0;'>{prediction}</h2>
                            <p style='color: #155724; font-size: 18px; margin: 10px 0;'>Confidence: <b>{confidence_pct:.2f}%</b></p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Detailed confidence chart
                        st.markdown("### 📊 Confidence Breakdown")
                        
                        confidence_data = {
                            "Cat": (1 - confidence) * 100,
                            "Dog": confidence * 100
                        }
                        
                        col_cat, col_dog = st.columns(2)
                        with col_cat:
                            st.metric("🐱 Cat Confidence", f"{confidence_data['Cat']:.2f}%")
                        with col_dog:
                            st.metric("🐶 Dog Confidence", f"{confidence_data['Dog']:.2f}%")
                        
                        # Progress bar
                        st.markdown("### 🎚️ Prediction Scale")
                        st.progress(float(confidence / 100))
                        st.caption("← More Cat  |  More Dog →")
        else:
            st.info("👆 Please upload an image to get started!")
            
            # Show example predictions
            with st.expander("📝 See Example Results"):
                st.write("""
                - **Cat Image**: Confidence ~85% (Cat)
                - **Dog Image**: Confidence ~90% (Dog)
                - **Mixed/Unclear**: Confidence ~50% (Uncertain)
                """)

# ABOUT PAGE
else:
    st.markdown("<h1 style='text-align: center;'>ℹ️ About This Project</h1>", 
                unsafe_allow_html=True)
    
    st.markdown("""
    ## 🎓 Project Overview
    This is a deep learning project that demonstrates the power of Convolutional Neural Networks (CNNs) 
    for image classification tasks.
    
    ## 🏗️ Architecture
    The model uses a multi-layer CNN architecture:
    
    ```
    Input Layer (150x150x3)
         ↓
    Conv2D (32 filters) + ReLU + MaxPool + Dropout
         ↓
    Conv2D (64 filters) + ReLU + MaxPool + Dropout
         ↓
    Conv2D (128 filters) + ReLU + MaxPool + Dropout
         ↓
    Conv2D (128 filters) + ReLU + MaxPool + Dropout
         ↓
    Flatten + Dense(512) + ReLU + Dropout
         ↓
    Dense(1) + Sigmoid (Output)
    ```
    
    ## 📚 Training Details
    - **Optimizer**: Adam
    - **Loss Function**: Binary Crossentropy
    - **Metric**: Accuracy
    - **Data Augmentation**: Yes (rotation, zoom, shift, flip)
    - **Epochs**: 20
    - **Batch Size**: 32
    
    ## 🔬 Real-World Applications
    
    ### 1. **Retail & E-Commerce**
    - Product classification and categorization
    - Fashion item detection
    - Quality control
    
    ### 2. **Healthcare**
    - Medical image analysis (X-rays, MRI scans)
    - Disease detection
    - Tumor classification
    
    ### 3. **Security**
    - Face recognition
    - Animal detection
    - Surveillance systems
    
    ### 4. **Agriculture**
    - Crop disease detection
    - Pest identification
    - Yield prediction
    
    ## 💻 Tech Stack
    - **Framework**: TensorFlow/Keras
    - **Frontend**: Streamlit
    - **Backend**: Python
    - **Libraries**: NumPy, PIL, scikit-learn
    
    ## 📞 Features
    ✅ Real-time image prediction
    ✅ High accuracy classification
    ✅ User-friendly interface
    ✅ Confidence scoring
    ✅ Fast processing
    
    ## 🚀 Future Enhancements
    - Multi-class classification
    - Model ensemble techniques
    - API for integration
    - Mobile app deployment
    - Explainable AI (LIME/SHAP)
    """)
    
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
    <p><b>Built with ❤️ using TensorFlow & Streamlit</b></p>
    <p>© 2026 AI Image Classification Project</p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col1:
    st.info("📚 Model: CNN")
with col2:
    st.success("✅ Framework: TensorFlow")
with col3:
    st.warning("🚀 Platform: Streamlit")
