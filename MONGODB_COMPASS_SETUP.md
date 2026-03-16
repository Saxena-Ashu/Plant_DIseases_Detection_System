# MongoDB Compass Setup Guide

## Quick Setup Instructions for Your PC

### 1. Download and Install MongoDB Compass
- Visit: https://www.mongodb.com/products/compass
- Download the Community Edition (Free)
- Install MongoDB Compass on your PC

### 2. Start MongoDB Database
- Open MongoDB Compass
- Click "Connect" (default connection to localhost:27017)
- If prompted, use connection string: `mongodb://localhost:27017/`

### 3. Install Python Dependencies
```bash
cd plant_disease_detection_system
pip install -r local_requirements.txt
```

### 4. Run the Application
```bash
python run_local.py
```
OR manually:
```bash
python main.py
```

### 5. Access the Application
- Open browser: http://localhost:5000
- Register with any phone number
- Use Demo OTP: **123456**

## Database Configuration

The application will automatically create these collections in MongoDB:
- **farmers** - User registration data
- **detections** - Disease detection history

## Troubleshooting

### MongoDB Connection Issues
- Ensure MongoDB Compass is running
- Check connection to localhost:27017
- Restart MongoDB service if needed

### Python Issues
- Use Python 3.11 or higher
- Install dependencies: `pip install -r local_requirements.txt`
- Check firewall settings for port 5000

## Demo Credentials
- **OTP for all registrations**: 123456
- **Phone numbers**: Any 10-digit number works
- **Languages**: English, Hindi supported

## Features Ready to Use
✓ AI disease detection (38+ diseases)
✓ YouTube video integration
✓ IFFCO fertilizer recommendations
✓ Farmer dashboard and history
✓ Multi-language support
✓ Mobile-responsive design

Your complete plant disease detection system is ready for deployment!