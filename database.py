import pymongo
import os
from bson.objectid import ObjectId
from datetime import datetime
import logging
from models import Farmer, Detection

class Database:
    def __init__(self):
        # MongoDB connection string for local MongoDB Compass
        mongo_uri = os.environ.get('MONGODB_URI', 'mongodb://127.0.0.1:27017/')
        self.client = pymongo.MongoClient(mongo_uri)
        self.db = self.client.crop_disease_detection
        
        # Collections
        self.farmers = self.db.farmers
        self.detections = self.db.detections
        
        # Create indexes
        self._create_indexes()
        
        logging.info("Database connection established")
    
    def _create_indexes(self):
        """Create database indexes for better performance"""
        try:
            self.farmers.create_index("phone", unique=True)
            self.detections.create_index("farmer_id")
            self.detections.create_index("created_at")
        except Exception as e:
            logging.warning(f"Index creation warning: {e}")
    
    def create_farmer(self, phone, name, language='en'):
        """Create a new farmer"""
        farmer = Farmer(phone, name, language)
        result = self.farmers.insert_one(farmer.to_dict())
        return result.inserted_id
    
    def get_farmer_by_phone(self, phone):
        """Get farmer by phone number"""
        return self.farmers.find_one({"phone": phone})
    
    def get_farmer_by_id(self, farmer_id):
        """Get farmer by ID"""
        return self.farmers.find_one({"_id": ObjectId(farmer_id)})
    
    def update_farmer_language(self, farmer_id, language):
        """Update farmer's language preference"""
        self.farmers.update_one(
            {"_id": ObjectId(farmer_id)},
            {"$set": {"language": language}}
        )
    
    def save_detection(self, farmer_id, image_data, prediction):
        """Save a disease detection"""
        detection = Detection(farmer_id, image_data, prediction)
        result = self.detections.insert_one(detection.to_dict())
        return result.inserted_id
    
    def get_detection(self, detection_id):
        """Get a specific detection"""
        return self.detections.find_one({"_id": ObjectId(detection_id)})
    
    def get_farmer_detections(self, farmer_id, limit=None):
        """Get all detections for a farmer"""
        query = {"farmer_id": ObjectId(farmer_id)}
        cursor = self.detections.find(query).sort("created_at", -1)
        
        if limit:
            cursor = cursor.limit(limit)
        
        return list(cursor)
    
    def get_detection_count(self, farmer_id):
        """Get total number of detections for a farmer"""
        return self.detections.count_documents({"farmer_id": ObjectId(farmer_id)})
    
    def get_cured_count(self, farmer_id):
        """Get number of cured cases for a farmer"""
        return self.detections.count_documents({
            "farmer_id": ObjectId(farmer_id),
            "is_cured": True
        })
    
    def mark_detection_cured(self, detection_id):
        """Mark a detection as cured"""
        self.detections.update_one(
            {"_id": ObjectId(detection_id)},
            {
                "$set": {
                    "is_cured": True,
                    "cure_date": datetime.utcnow()
                }
            }
        )
    
    def get_disease_statistics(self):
        """Get disease statistics across all farmers"""
        pipeline = [
            {"$group": {
                "_id": "$prediction.disease",
                "count": {"$sum": 1}
            }},
            {"$sort": {"count": -1}}
        ]
        return list(self.detections.aggregate(pipeline))
