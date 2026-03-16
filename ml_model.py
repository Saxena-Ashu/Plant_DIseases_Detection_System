import numpy as np
from PIL import Image
import cv2
import os
import logging
import random

class PlantDiseaseModel:
    def __init__(self):
        self.model = None
        self.class_names = [
            'Apple___Apple_scab',
            'Apple___Black_rot',
            'Apple___Cedar_apple_rust',
            'Apple___healthy',
            'Blueberry___healthy',
            'Cherry_(including_sour)___Powdery_mildew',
            'Cherry_(including_sour)___healthy',
            'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
            'Corn_(maize)___Common_rust_',
            'Corn_(maize)___Northern_Leaf_Blight',
            'Corn_(maize)___healthy',
            'Grape___Black_rot',
            'Grape___Esca_(Black_Measles)',
            'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
            'Grape___healthy',
            'Orange___Haunglongbing_(Citrus_greening)',
            'Peach___Bacterial_spot',
            'Peach___healthy',
            'Pepper,_bell___Bacterial_spot',
            'Pepper,_bell___healthy',
            'Potato___Early_blight',
            'Potato___Late_blight',
            'Potato___healthy',
            'Raspberry___healthy',
            'Soybean___healthy',
            'Squash___Powdery_mildew',
            'Strawberry___Leaf_scorch',
            'Strawberry___healthy',
            'Tomato___Bacterial_spot',
            'Tomato___Early_blight',
            'Tomato___Late_blight',
            'Tomato___Leaf_Mold',
            'Tomato___Septoria_leaf_spot',
            'Tomato___Spider_mites Two-spotted_spider_mite',
            'Tomato___Target_Spot',
            'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
            'Tomato___Tomato_mosaic_virus',
            'Tomato___healthy'
        ]
        self.load_model()
    
    def load_model(self):
        """Load or create the CNN model"""
        # For demo purposes, we'll use a simple prediction logic
        # In production, this would load a trained TensorFlow/Keras model
        self.model = "demo_model"
        logging.info("Demo model initialized successfully")
    
    def create_model(self):
        """Create a new CNN model"""
        logging.info("Demo model created successfully")
        # This would contain actual model creation code in production
        pass
    
    def preprocess_image(self, image):
        """Preprocess image for prediction"""
        if isinstance(image, str):
            image = Image.open(image)

        # Convert to RGB if needed
        if image.mode != 'RGB':
            image = image.convert('RGB')

        # Resize to model input size
        image = image.resize((128, 128))

        # Convert to numpy array and normalize values (0–1)
        image_array = np.array(image).astype('float32') / 255.0   # ✅ normalization added

        # Add batch dimension
        image_array = np.expand_dims(image_array, axis=0)

        return image_array

    
    def predict(self, image):
        """Predict plant disease from image"""
        try:
            # Preprocess image
            processed_image = self.preprocess_image(image)
            
            # Make prediction (demo version)
            # In production, this would use: predictions = self.model.predict(processed_image)
            predicted_class_idx = self._demo_predict(processed_image)
            confidence = random.uniform(0.75, 0.95)  # Demo confidence
            
            predicted_class = self.class_names[predicted_class_idx]
            
            # Parse class name
            plant, disease = self._parse_class_name(predicted_class)
            
            # Get treatment recommendations
            treatment = self._get_treatment_recommendations(plant, disease)
            
            return {
                'plant': plant,
                'disease': disease,
                'confidence': confidence,
                'treatment': treatment,
                'raw_prediction': predicted_class
            }
            
        except Exception as e:
            logging.error(f"Error during prediction: {e}")
            return {
                'plant': 'Unknown',
                'disease': 'Could not detect disease',
                'confidence': 0.0,
                'treatment': 'Please consult an agricultural expert',
                'raw_prediction': 'error'
            }
    
    def _parse_class_name(self, class_name):
        """Parse plant and disease from class name"""
        parts = class_name.split('___')
        if len(parts) >= 2:
            plant = parts[0].replace('_', ' ').replace('(', '').replace(')', '')
            disease = parts[1].replace('_', ' ')
            return plant, disease
        return 'Unknown', 'Unknown'
    
    def _get_treatment_recommendations(self, plant, disease):
        """Get treatment recommendations based on plant and disease"""
        treatments = {
            'Apple scab': 'Apply fungicides like Captan or Mancozeb. Remove fallen leaves and improve air circulation.',
            'Black rot': 'Use copper-based fungicides. Prune infected branches and improve drainage.',
            'Cedar apple rust': 'Apply preventive fungicides in spring. Remove nearby juniper trees if possible.',
            'Powdery mildew': 'Use sulfur-based fungicides. Improve air circulation and avoid overhead watering.',
            'Cercospora leaf spot': 'Apply fungicides containing chlorothalonil. Practice crop rotation.',
            'Common rust': 'Use resistant varieties. Apply fungicides if infection is severe.',
            'Northern Leaf Blight': 'Apply fungicides like propiconazole. Practice crop rotation and remove crop residues.',
            'Esca': 'No effective chemical treatment. Prune infected parts and improve vine nutrition.',
            'Leaf blight': 'Apply copper-based fungicides. Improve air circulation and avoid overhead irrigation.',
            'Haunglongbing': 'No cure available. Remove infected trees and control Asian citrus psyllid.',
            'Bacterial spot': 'Apply copper-based bactericides. Use resistant varieties and drip irrigation.',
            'Early blight': 'Apply fungicides like chlorothalonil. Practice crop rotation and mulching.',
            'Late blight': 'Apply fungicides like metalaxyl. Improve air circulation and avoid overhead watering.',
            'Leaf Mold': 'Improve ventilation. Apply fungicides containing chlorothalonil.',
            'Septoria leaf spot': 'Apply fungicides like azoxystrobin. Practice crop rotation.',
            'Spider mites': 'Use miticides or predatory mites. Increase humidity and improve air circulation.',
            'Target Spot': 'Apply fungicides like chlorothalonil. Practice crop rotation and mulching.',
            'Yellow Leaf Curl Virus': 'Control whiteflies. Use resistant varieties and reflective mulches.',
            'mosaic virus': 'No chemical treatment. Remove infected plants and control aphids.',
            'Leaf scorch': 'Improve irrigation. Apply balanced fertilizers and mulch around plants.',
            'healthy': 'Plant appears healthy. Continue regular care and monitoring.'
        }
        
        for key, treatment in treatments.items():
            if key.lower() in disease.lower():
                return treatment
        
        return 'Consult with local agricultural extension office for specific treatment recommendations.'
    
    def _demo_predict(self, processed_image):
        """Improved demo prediction logic"""
        image_array = processed_image[0]  # remove batch dim
        avg_green = np.mean(image_array[:, :, 1])
        avg_red = np.mean(image_array[:, :, 0])
        avg_brightness = np.mean(image_array)

        # Compute color balance (helps detect yellow/brown leaves)
        green_to_red_ratio = avg_green / (avg_red + 1e-6)

        if avg_green > 0.6 and avg_brightness > 0.5:
            # Likely healthy
            healthy_indices = [i for i, n in enumerate(self.class_names) if 'healthy' in n.lower()]
            return random.choice(healthy_indices) if healthy_indices else 0

        elif avg_brightness < 0.35 or green_to_red_ratio < 0.9:
            # Dark or brownish -> possible blight
            blight_indices = [i for i, n in enumerate(self.class_names) if 'blight' in n.lower()]
            return random.choice(blight_indices) if blight_indices else 30

        else:
            # Random mild disease
            disease_indices = [i for i, n in enumerate(self.class_names) if 'healthy' not in n.lower()]
            return random.choice(disease_indices) if disease_indices else 20
