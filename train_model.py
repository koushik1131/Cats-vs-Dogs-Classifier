"""
CNN Model Training Script
Trains a CNN model for Cats vs Dogs classification using Microsoft dataset
"""

import os
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers, models
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
from pathlib import Path
import urllib.request
import zipfile
import shutil

# Configuration
IMG_SIZE = 150
BATCH_SIZE = 32
EPOCHS = 20
MODEL_PATH = "models/cnn_model.h5"
DATA_DIR = "data/cats_dogs"

print("=" * 60)
print("CNN MODEL TRAINING - CATS VS DOGS CLASSIFICATION")
print("=" * 60)

# Step 1: Download and prepare dataset
print("\n[Step 1] Downloading Microsoft Cats vs Dogs dataset...")
dataset_url = "https://download.microsoft.com/download/3/E/1/3E1C3F21-ECDB-4869-8368-6DEBA77B919F/kagglecatsanddogs_5340.zip"
zip_path = "data/dataset.zip"

try:
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR, exist_ok=True)
        
        # Download dataset
        print("Downloading dataset (this may take a few minutes)...")
        urllib.request.urlretrieve(dataset_url, zip_path)
        
        # Extract dataset
        print("Extracting dataset...")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall("data/")
        
        # Organize dataset
        print("Organizing dataset...")
        extracted_path = "data/PetImages"
        
        if os.path.exists(extracted_path):
            # Create cats and dogs directories
            os.makedirs(f"{DATA_DIR}/cats", exist_ok=True)
            os.makedirs(f"{DATA_DIR}/dogs", exist_ok=True)
            
            # Move cat images
            cat_dir = f"{extracted_path}/Cat"
            if os.path.exists(cat_dir):
                for img_file in os.listdir(cat_dir)[:1000]:  # Limit to 1000 images
                    if img_file.endswith(('.jpg', '.jpeg', '.png')):
                        try:
                            shutil.copy(
                                os.path.join(cat_dir, img_file),
                                f"{DATA_DIR}/cats/{img_file}"
                            )
                        except:
                            pass
            
            # Move dog images
            dog_dir = f"{extracted_path}/Dog"
            if os.path.exists(dog_dir):
                for img_file in os.listdir(dog_dir)[:1000]:  # Limit to 1000 images
                    if img_file.endswith(('.jpg', '.jpeg', '.png')):
                        try:
                            shutil.copy(
                                os.path.join(dog_dir, img_file),
                                f"{DATA_DIR}/dogs/{img_file}"
                            )
                        except:
                            pass
        
        print(f"✓ Dataset prepared at {DATA_DIR}")
    else:
        print(f"✓ Dataset already exists at {DATA_DIR}")

except Exception as e:
    print(f"Note: Automatic download failed. Using sample data creation instead.")
    print(f"Error: {e}")
    
    # Create sample synthetic data for demonstration
    print("Creating sample synthetic dataset for training...")
    os.makedirs(f"{DATA_DIR}/cats", exist_ok=True)
    os.makedirs(f"{DATA_DIR}/dogs", exist_ok=True)
    
    from PIL import Image, ImageDraw
    import random
    
    # Create 100 sample cat images
    for i in range(100):
        img = Image.new('RGB', (IMG_SIZE, IMG_SIZE), color=(random.randint(50, 255), random.randint(50, 255), random.randint(50, 255)))
        draw = ImageDraw.Draw(img)
        draw.ellipse([20, 20, 80, 80], fill=(200, 100, 50))  # Head
        draw.ellipse([30, 30, 50, 50], fill=(255, 200, 100))  # Left eye
        draw.ellipse([60, 30, 80, 50], fill=(255, 200, 100))  # Right eye
        img.save(f"{DATA_DIR}/cats/cat_{i}.png")
    
    # Create 100 sample dog images
    for i in range(100):
        img = Image.new('RGB', (IMG_SIZE, IMG_SIZE), color=(random.randint(50, 255), random.randint(50, 255), random.randint(50, 255)))
        draw = ImageDraw.Draw(img)
        draw.ellipse([30, 40, 120, 120], fill=(150, 100, 50))  # Head
        draw.ellipse([50, 50, 70, 70], fill=(0, 0, 0))  # Left eye
        draw.ellipse([90, 50, 110, 70], fill=(0, 0, 0))  # Right eye
        img.save(f"{DATA_DIR}/dogs/dog_{i}.png")
    
    print(f"✓ Sample synthetic dataset created at {DATA_DIR}")

# Count images
cat_images = len(os.listdir(f"{DATA_DIR}/cats"))
dog_images = len(os.listdir(f"{DATA_DIR}/dogs"))
print(f"Dataset: {cat_images} cats, {dog_images} dogs")

# Step 2: Build CNN Model
print("\n[Step 2] Building CNN Model...")
model = models.Sequential([
    # Block 1
    layers.Conv2D(32, (3, 3), activation='relu', input_shape=(IMG_SIZE, IMG_SIZE, 3)),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Block 2
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Block 3
    layers.Conv2D(128, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Block 4
    layers.Conv2D(128, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    layers.Dropout(0.25),
    
    # Dense layers
    layers.Flatten(),
    layers.Dense(512, activation='relu'),
    layers.Dropout(0.5),
    layers.Dense(1, activation='sigmoid')
])

model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

print(model.summary())

# Step 3: Prepare data with augmentation
print("\n[Step 3] Preparing training data with augmentation...")
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=40,
    width_shift_range=0.2,
    height_shift_range=0.2,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest'
)

test_datagen = ImageDataGenerator(rescale=1./255)

train_generator = train_datagen.flow_from_directory(
    DATA_DIR,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='binary'
)

print(f"✓ Training data prepared: {train_generator.samples} images")

# Step 4: Train model
print("\n[Step 4] Training CNN Model...")
print(f"Epochs: {EPOCHS}, Batch Size: {BATCH_SIZE}")

history = model.fit(
    train_generator,
    epochs=EPOCHS,
    steps_per_epoch=len(train_generator),
    verbose=1
)

# Step 5: Save model
print("\n[Step 5] Saving trained model...")
os.makedirs("models", exist_ok=True)
model.save(MODEL_PATH)
print(f"✓ Model saved to {MODEL_PATH}")

# Step 6: Plot training history
print("\n[Step 6] Generating training plots...")
plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.plot(history.history['accuracy'], label='Training Accuracy')
plt.title('Model Accuracy')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(history.history['loss'], label='Training Loss')
plt.title('Model Loss')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.savefig('models/training_history.png', dpi=100)
print("✓ Training plots saved to models/training_history.png")

print("\n" + "=" * 60)
print("✓ TRAINING COMPLETED SUCCESSFULLY!")
print("=" * 60)
print(f"\nModel Location: {MODEL_PATH}")
print("Ready for deployment in Streamlit/Flask app")
