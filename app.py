import os
import logging
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
import pymongo
from datetime import datetime
import random
import string
from ml_model import PlantDiseaseModel
from database import Database
from utils import translate_text, get_youtube_videos, get_iffco_recommendations
import cv2
import numpy as np
from PIL import Image
import io
import base64

# Configure logging
logging.basicConfig(level=logging.DEBUG)

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "fallback_secret_key_for_development")

# Configuration
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize components
db = Database()
ml_model = PlantDiseaseModel()

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def generate_otp():
    return ''.join(random.choices(string.digits, k=6))

@app.route('/')
def index():
    if 'farmer_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        phone = request.form.get('phone')
        name = request.form.get('name')
        language = request.form.get('language', 'en')
        
        if not phone or not name:
            flash('Phone number and name are required', 'error')
            return render_template('register.html')
        
        # Check if farmer already exists
        existing_farmer = db.get_farmer_by_phone(phone)
        if existing_farmer:
            flash('Farmer with this phone number already exists', 'error')
            return render_template('register.html')
        
        # Generate OTP (for demo purposes, using fixed OTP: 123456)
        otp = '123456'  # In production, this would be sent via SMS
        session['registration_data'] = {
            'phone': phone,
            'name': name,
            'language': language,
            'otp': otp
        }
        
        flash(f'OTP sent to {phone}. Use OTP: {otp}', 'info')
        return redirect(url_for('verify_otp'))
    
    return render_template('register.html')

@app.route('/verify_otp', methods=['GET', 'POST'])
def verify_otp():
    if 'registration_data' not in session:
        return redirect(url_for('register'))
    
    if request.method == 'POST':
        entered_otp = request.form.get('otp')
        stored_otp = session['registration_data']['otp']
        
        if entered_otp == stored_otp:
            # Create farmer account
            farmer_data = session['registration_data']
            farmer_id = db.create_farmer(
                phone=farmer_data['phone'],
                name=farmer_data['name'],
                language=farmer_data['language']
            )
            
            session['farmer_id'] = str(farmer_id)
            session['farmer_language'] = farmer_data['language']
            session.pop('registration_data', None)
            
            flash('Registration successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid OTP. Please try again.', 'error')
    
    return render_template('register.html', verify_otp=True)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        phone = request.form.get('phone')
        
        if not phone:
            flash('Phone number is required', 'error')
            return render_template('login.html')
        
        farmer = db.get_farmer_by_phone(phone)
        if farmer:
            # Generate OTP for login (demo: 123456)
            otp = '123456'
            session['login_data'] = {
                'phone': phone,
                'farmer_id': str(farmer['_id']),
                'otp': otp
            }
            
            flash(f'OTP sent to {phone}. Use OTP: {otp}', 'info')
            return redirect(url_for('verify_login_otp'))
        else:
            flash('No account found with this phone number', 'error')
    
    return render_template('login.html')

@app.route('/verify_login_otp', methods=['GET', 'POST'])
def verify_login_otp():
    if 'login_data' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        entered_otp = request.form.get('otp')
        stored_otp = session['login_data']['otp']
        
        if entered_otp == stored_otp:
            farmer_id = session['login_data']['farmer_id']
            farmer = db.get_farmer_by_id(farmer_id)
            
            session['farmer_id'] = farmer_id
            session['farmer_language'] = farmer.get('language', 'en') if farmer else 'en'
            session.pop('login_data', None)
            
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid OTP. Please try again.', 'error')
    
    return render_template('login.html', verify_otp=True)

@app.route('/dashboard')
def dashboard():
    if 'farmer_id' not in session:
        return redirect(url_for('login'))
    
    farmer_id = session['farmer_id']
    farmer = db.get_farmer_by_id(farmer_id)
    recent_detections = db.get_farmer_detections(farmer_id, limit=5)
    
    # Get statistics
    total_detections = db.get_detection_count(farmer_id)
    cured_count = db.get_cured_count(farmer_id)
    
    return render_template('dashboard.html', 
                         farmer=farmer, 
                         recent_detections=recent_detections,
                         total_detections=total_detections,
                         cured_count=cured_count)

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if 'farmer_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file selected', 'error')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected', 'error')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            try:
                # Read image
                image_bytes = file.read()
                image = Image.open(io.BytesIO(image_bytes))
                
                # Convert to RGB if needed
                if image.mode != 'RGB':
                    image = image.convert('RGB')
                
                # Predict disease
                prediction = ml_model.predict(image)
                
                # Save detection to database
                farmer_id = session['farmer_id']
                detection_id = db.save_detection(
                    farmer_id=farmer_id,
                    image_data=base64.b64encode(image_bytes).decode('utf-8'),
                    prediction=prediction
                )
                
                # Get YouTube videos and IFFCO recommendations
                youtube_videos = get_youtube_videos(prediction['disease'])
                iffco_recommendations = get_iffco_recommendations(prediction['disease'])
                
                return render_template('results.html',
                                     prediction=prediction,
                                     youtube_videos=youtube_videos,
                                     iffco_recommendations=iffco_recommendations,
                                     detection_id=str(detection_id))
                
            except Exception as e:
                logging.error(f"Error processing image: {str(e)}")
                flash('Error processing image. Please try again.', 'error')
                return redirect(request.url)
        else:
            flash('Invalid file format. Please upload PNG, JPG, JPEG, or GIF files.', 'error')
    
    return render_template('upload.html')

@app.route('/results/<detection_id>')
def results(detection_id):
    if 'farmer_id' not in session:
        return redirect(url_for('login'))
    
    detection = db.get_detection(detection_id)
    if not detection or str(detection['farmer_id']) != session['farmer_id']:
        flash('Detection not found', 'error')
        return redirect(url_for('dashboard'))
    
    # Get YouTube videos and IFFCO recommendations
    youtube_videos = get_youtube_videos(detection['prediction']['disease'])
    iffco_recommendations = get_iffco_recommendations(detection['prediction']['disease'])
    
    return render_template('results.html',
                         prediction=detection['prediction'],
                         youtube_videos=youtube_videos,
                         iffco_recommendations=iffco_recommendations,
                         detection_id=detection_id,
                         detection=detection)

@app.route('/mark_cured/<detection_id>')
def mark_cured(detection_id):
    if 'farmer_id' not in session:
        return redirect(url_for('login'))
    
    db.mark_detection_cured(detection_id)
    flash('Treatment marked as successful!', 'success')
    return redirect(url_for('history'))

@app.route('/history')
def history():
    if 'farmer_id' not in session:
        return redirect(url_for('login'))
    
    farmer_id = session['farmer_id']
    detections = db.get_farmer_detections(farmer_id)
    
    return render_template('history.html', detections=detections)

@app.route('/change_language/<language>')
def change_language(language):
    if 'farmer_id' in session:
        farmer_id = session['farmer_id']
        db.update_farmer_language(farmer_id, language)
        session['farmer_language'] = language
        flash('Language updated successfully!', 'success')
    
    return redirect(request.referrer or url_for('index'))

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))

@app.context_processor
def inject_globals():
    farmer_language = session.get('farmer_language', 'en')
    return {
        'farmer_language': farmer_language,
        'translate_text': translate_text
    }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
