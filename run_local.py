#!/usr/bin/env python3
"""
Local deployment script for Plant Disease Detection System
Run this file to start the application on your local machine
"""

import os
import sys
import subprocess
import webbrowser
import time

def check_mongodb():
    """Check if MongoDB is running"""
    try:
        import pymongo
        client = pymongo.MongoClient('mongodb://127.0.0.1:27017/', serverSelectionTimeoutMS=2000)
        client.server_info()
        print("✓ MongoDB is running")
        return True
    except:
        print("✗ MongoDB is not running")
        print("  Please start MongoDB Compass or MongoDB service")
        return False

def install_dependencies():
    """Install required dependencies"""
    print("Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'local_requirements.txt'])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("✗ Failed to install dependencies")
        return False

def start_application():
    """Start the Flask application"""
    print("Starting Plant Disease Detection System...")
    
    # Set environment variables
    os.environ['FLASK_APP'] = 'main.py'
    os.environ['FLASK_ENV'] = 'development'
    
    # Start the application
    try:
        from app import app
        print("✓ Application started successfully")
        print("🌱 Plant Disease Detection System is running!")
        print("📱 Open your browser and visit: http://localhost:5000")
        print("📞 Demo OTP for registration/login: 123456")
        print("\nPress Ctrl+C to stop the application")
        
        # Automatically open browser
        webbrowser.open('http://localhost:5000')
        
        # Run the app
        app.run(host='0.0.0.0', port=5000, debug=True)
        
    except Exception as e:
        print(f"✗ Failed to start application: {e}")
        return False

def main():
    """Main function"""
    print("=" * 60)
    print("🌾 Plant Disease Detection System - Local Setup")
    print("=" * 60)
    
    # Check MongoDB
    if not check_mongodb():
        print("\n📋 Setup Instructions:")
        print("1. Download and install MongoDB Compass")
        print("2. Start MongoDB service")
        print("3. Run this script again")
        return
    
    # Install dependencies
    if not install_dependencies():
        print("\n📋 Manual Installation:")
        print("Run: pip install -r local_requirements.txt")
        return
    
    # Start application
    start_application()

if __name__ == '__main__':
    main()