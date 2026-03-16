# Plant Disease Detection System - Setup Instructions

## Overview
This is a complete Flask-based plant disease detection system that uses AI to identify crop diseases from leaf images. The system provides treatment recommendations, YouTube video guides, and IFFCO fertilizer suggestions.

## Features
- **Universal Disease Detection**: Supports 38 different plant diseases across multiple crops
- **AI-Powered Analysis**: Uses CNN model for accurate disease identification 
- **Multi-language Support**: English and Hindi with Google Translate integration
- **OTP-based Authentication**: Secure farmer registration and login
- **Treatment Recommendations**: Detailed treatment suggestions with IFFCO products
- **Educational Videos**: Embedded YouTube videos for treatment guidance
- **Detection History**: Complete tracking of past diagnoses and treatments
- **Mobile-Friendly**: Responsive design that works on all devices

## Prerequisites
1. **Python 3.11+**
2. **MongoDB Compass** (for local database)
3. **Internet Connection** (for Google Translate and YouTube APIs)

## Local Setup Instructions

### 1. Install MongoDB Compass
- Download and install MongoDB Compass from https://www.mongodb.com/products/compass
- Start MongoDB service (usually runs on mongodb://localhost:27017/)

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

Required packages:
- Flask==3.0.0
- pymongo==4.6.1
- googletrans==4.0.0rc1
- opencv-python==4.8.1.78
- Pillow==10.1.0
- numpy==1.24.3
- requests==2.31.0
- gunicorn==21.2.0
- Werkzeug==3.0.1

### 3. Environment Variables (Optional)
Create a `.env` file in the project root:
```
MONGODB_URI=mongodb://localhost:27017/
SESSION_SECRET=your_secret_key_here
YOUTUBE_API_KEY=your_youtube_api_key_here
```

### 4. Run the Application
```bash
python main.py
```
or 
```bash
gunicorn --bind 0.0.0.0:5000 --reuse-port --reload main:app
```

The application will be available at: http://localhost:5000

## Project Structure
```
├── app.py                 # Main Flask application
├── main.py               # Application entry point
├── models.py             # Database models
├── database.py           # MongoDB operations
├── ml_model.py           # Disease detection model
├── utils.py              # Utility functions (translation, YouTube, IFFCO)
├── static/
│   ├── css/style.css     # Custom styles
│   ├── js/main.js        # JavaScript functionality
│   └── model/            # ML model files
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── register.html     # Registration page
│   ├── login.html        # Login page
│   ├── dashboard.html    # Farmer dashboard
│   ├── upload.html       # Image upload page
│   ├── results.html      # Detection results
│   └── history.html      # Detection history
└── setup_instructions.md # This file
```

## Usage Guide

### 1. Farmer Registration
- Visit http://localhost:5000
- Click "Register" and enter name, phone number
- Select preferred language (English/Hindi)
- Enter OTP: 123456 (demo OTP)

### 2. Disease Detection
- Upload a clear image of a diseased leaf
- System analyzes the image using AI
- View disease diagnosis with confidence level
- Get treatment recommendations and IFFCO products
- Watch educational YouTube videos

### 3. Treatment Tracking
- Mark treatments as successful when cured
- View complete history of all detections
- Track success rate and statistics

## API Integrations

### YouTube Videos
- System searches for educational videos related to detected diseases
- Videos are embedded directly in the results page
- Provides treatment guidance and farming tips

### IFFCO Recommendations
- Comprehensive fertilizer and chemical suggestions
- Specific dosage instructions
- Application timing and methods
- Contact information for local dealers

### Google Translate
- Real-time translation between English and Hindi
- Supports disease names, treatments, and UI text
- Seamless language switching

## Database Schema

### Farmers Collection
```json
{
  "_id": ObjectId,
  "name": "String",
  "phone": "String (unique)",
  "language": "en|hi",
  "created_at": "DateTime"
}
```

### Detections Collection
```json
{
  "_id": ObjectId,
  "farmer_id": ObjectId,
  "image_data": "Base64 String",
  "prediction": {
    "plant": "String",
    "disease": "String", 
    "confidence": "Float",
    "treatment": "String"
  },
  "is_cured": "Boolean",
  "cure_date": "DateTime",
  "created_at": "DateTime"
}
```

## Supported Diseases
The system can detect 38 different plant diseases including:
- Apple: Scab, Black rot, Cedar apple rust
- Tomato: Early blight, Late blight, Leaf mold, etc.
- Corn: Common rust, Northern leaf blight
- Potato: Early blight, Late blight
- And many more across different crops

## Customization

### Adding New Diseases
1. Update `class_names` in `ml_model.py`
2. Add treatment recommendations in `_get_treatment_recommendations()`
3. Update IFFCO recommendations in `utils.py`

### Styling Changes
- Modify `static/css/style.css` for visual customization
- Templates use Bootstrap with custom agricultural theme

### API Keys Setup
- Get YouTube Data API key from Google Cloud Console
- Add to environment variables for video integration

## Production Deployment
1. Set up production MongoDB database
2. Configure environment variables
3. Use proper WSGI server (gunicorn recommended)
4. Set up SSL certificates
5. Configure domain and DNS

## Troubleshooting

### Common Issues
1. **MongoDB Connection Error**: Ensure MongoDB Compass is running
2. **Import Errors**: Verify all dependencies are installed
3. **Translation Issues**: Check internet connection
4. **Video Loading**: Verify YouTube API key (optional)

### Development Mode
- Set `debug=True` in `app.py` for detailed error messages
- Check browser console for JavaScript errors
- Use MongoDB Compass to inspect database records

## License
This project is for educational and agricultural support purposes.

## Support
For technical support or feature requests, please contact your system administrator.