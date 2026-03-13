"""
Utility script for standalone predictions
Can be used to test the model on individual images
"""

import os
import sys
import numpy as np
import tensorflow as tf
from tensorflow import keras
from PIL import Image
import argparse
from pathlib import Path

MODEL_PATH = "models/cnn_model.h5"

def load_model():
    """Load trained model"""
    if not os.path.exists(MODEL_PATH):
        print(f"❌ Model not found at {MODEL_PATH}")
        print("Please run: python train_model.py")
        return None
    
    try:
        model = keras.models.load_model(MODEL_PATH)
        return model
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return None

def preprocess_image(image_path):
    """Preprocess image for prediction"""
    try:
        img = Image.open(image_path)
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Resize to model input size
        img = img.resize((150, 150))
        
        # Normalize pixel values
        img_array = np.array(img) / 255.0
        img_array = np.expand_dims(img_array, axis=0)
        
        return img_array, img
    except Exception as e:
        print(f"❌ Error processing image: {e}")
        return None, None

def predict(model, image_array):
    """Make prediction"""
    try:
        prediction = model.predict(image_array, verbose=0)[0][0]
        return prediction
    except Exception as e:
        print(f"❌ Error during prediction: {e}")
        return None

def classify_image(image_path):
    """Complete pipeline for image classification"""
    
    print("\n" + "=" * 60)
    print("IMAGE CLASSIFICATION - CATS VS DOGS")
    print("=" * 60)
    print(f"\n📸 Image: {image_path}")
    
    # Check if file exists
    if not os.path.exists(image_path):
        print(f"❌ File not found: {image_path}")
        return
    
    # Load model
    print("\n⏳ Loading model...")
    model = load_model()
    if model is None:
        return
    print("✓ Model loaded")
    
    # Preprocess image
    print("⏳ Processing image...")
    img_array, original_img = preprocess_image(image_path)
    if img_array is None:
        return
    print("✓ Image processed")
    
    # Make prediction
    print("⏳ Making prediction...")
    raw_score = predict(model, img_array)
    if raw_score is None:
        return
    print("✓ Prediction complete\n")
    
    # Interpret results
    if raw_score > 0.5:
        label = "🐶 DOG"
        confidence = raw_score * 100
    else:
        label = "🐱 CAT"
        confidence = (1 - raw_score) * 100
    
    # Display results
    print("=" * 60)
    print("RESULTS")
    print("=" * 60)
    print(f"Classification: {label}")
    print(f"Confidence: {confidence:.2f}%")
    print(f"Raw Score: {raw_score:.4f}")
    print("=" * 60 + "\n")
    
    # Confidence breakdown
    cat_conf = (1 - raw_score) * 100
    dog_conf = raw_score * 100
    
    print("Confidence Breakdown:")
    print(f"  🐱 Cat: {cat_conf:6.2f}% ", end="")
    print("█" * int(cat_conf / 5), end="")
    print()
    print(f"  🐶 Dog: {dog_conf:6.2f}% ", end="")
    print("█" * int(dog_conf / 5), end="")
    print()
    print()
    
    # Interpretation
    if confidence > 80:
        certainty = "Very High"
    elif confidence > 60:
        certainty = "High"
    elif confidence > 55:
        certainty = "Moderate"
    else:
        certainty = "Low/Uncertain"
    
    print(f"Certainty Level: {certainty}")
    print("=" * 60 + "\n")

def batch_predict(folder_path):
    """Predict on multiple images in a folder"""
    
    print("\n" + "=" * 60)
    print("BATCH IMAGE CLASSIFICATION")
    print("=" * 60)
    
    if not os.path.isdir(folder_path):
        print(f"❌ Folder not found: {folder_path}")
        return
    
    # Load model once
    print("\n⏳ Loading model...")
    model = load_model()
    if model is None:
        return
    print("✓ Model loaded\n")
    
    # Supported image extensions
    image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'}
    
    # Get all images
    image_files = [f for f in os.listdir(folder_path) 
                   if os.path.splitext(f)[1].lower() in image_extensions]
    
    if not image_files:
        print(f"❌ No images found in {folder_path}")
        return
    
    print(f"Found {len(image_files)} images\n")
    print("-" * 60)
    
    results = []
    
    for idx, img_file in enumerate(image_files, 1):
        img_path = os.path.join(folder_path, img_file)
        
        try:
            # Preprocess and predict
            img_array, _ = preprocess_image(img_path)
            if img_array is None:
                continue
            
            raw_score = predict(model, img_array)
            if raw_score is None:
                continue
            
            # Interpret
            if raw_score > 0.5:
                label = "Dog"
                confidence = raw_score * 100
            else:
                label = "Cat"
                confidence = (1 - raw_score) * 100
            
            results.append({
                'file': img_file,
                'label': label,
                'confidence': confidence,
                'raw_score': raw_score
            })
            
            print(f"{idx:3d}. {img_file:40s} → {label:4s} ({confidence:6.2f}%)")
        
        except Exception as e:
            print(f"{idx:3d}. {img_file:40s} → ERROR: {str(e)[:30]}")
    
    print("-" * 60)
    print(f"\nProcessed: {len(results)}/{len(image_files)} images\n")
    
    # Summary statistics
    if results:
        cats = sum(1 for r in results if r['label'] == 'Cat')
        dogs = sum(1 for r in results if r['label'] == 'Dog')
        avg_confidence = np.mean([r['confidence'] for r in results])
        
        print("Summary:")
        print(f"  🐱 Cats: {cats} ({cats/len(results)*100:.1f}%)")
        print(f"  🐶 Dogs: {dogs} ({dogs/len(results)*100:.1f}%)")
        print(f"  📊 Average Confidence: {avg_confidence:.2f}%\n")

def main():
    parser = argparse.ArgumentParser(
        description='Cats vs Dogs Image Classification',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python predict.py image.jpg                    # Classify single image
  python predict.py --batch ./images/            # Batch classify images
        """
    )
    
    parser.add_argument('--image', '-i', 
                       help='Path to image file for classification')
    parser.add_argument('--batch', '-b', 
                       help='Path to folder with images for batch classification')
    parser.add_argument('--model', '-m', 
                       default=MODEL_PATH,
                       help=f'Path to model file (default: {MODEL_PATH})')
    
    args = parser.parse_args()
    
    if args.batch:
        batch_predict(args.batch)
    elif args.image:
        classify_image(args.image)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
