# Plant Disease Detection System

## Overview

This is a Flask-based web application that uses machine learning to identify plant diseases from uploaded leaf images. The system serves farmers by providing instant disease diagnosis with treatment recommendations, educational videos, and multilingual support (English and Hindi). It features user authentication via OTP, detection history tracking, and integrates with external services like IFFCO for agricultural recommendations.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates with Bootstrap for responsive UI
- **JavaScript**: Vanilla JavaScript for file upload handling, drag-and-drop functionality, and interactive features
- **Styling**: Custom CSS with Bootstrap integration, featuring a green agricultural theme
- **Multilingual Support**: Dynamic template rendering based on user language preference (English/Hindi)

### Backend Architecture
- **Web Framework**: Flask with session-based authentication
- **Application Structure**: Modular design with separate modules for database operations, ML model, and utilities
- **Authentication**: OTP-based login system without traditional passwords
- **File Handling**: Secure file upload with image processing using PIL and OpenCV
- **API Integration**: RESTful endpoints for disease detection and user management

### Machine Learning Integration
- **Framework**: TensorFlow/Keras for plant disease classification
- **Model**: Pre-trained CNN model supporting 38 plant disease classes
- **Image Processing**: PIL and OpenCV for image preprocessing and base64 encoding
- **Prediction Pipeline**: Real-time inference with confidence scoring

### Data Storage Solutions
- **Primary Database**: MongoDB for document-based storage
- **Collections**: Farmers collection for user data, Detections collection for diagnosis history
- **Data Models**: Python classes (Farmer, Detection) with MongoDB serialization
- **Indexing**: Performance optimization with indexes on phone numbers and timestamps
- **File Storage**: Base64 encoded images stored directly in MongoDB documents

### External Dependencies

- **Database**: MongoDB (local development setup with MongoDB Compass)
- **Translation Service**: Google Translate API via googletrans library for Hindi translation
- **Video Content**: YouTube Data API v3 for educational video recommendations
- **Agricultural Data**: IFFCO API integration for treatment recommendations
- **Image Processing**: OpenCV and PIL for image manipulation
- **ML Framework**: TensorFlow for disease classification model
- **Web Framework**: Flask with Werkzeug for file handling and security
- **UI Framework**: Bootstrap with Font Awesome icons for responsive design

The system is designed for scalability with environment-based configuration and supports both local development and production deployment scenarios.