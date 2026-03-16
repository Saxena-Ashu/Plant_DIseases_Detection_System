from datetime import datetime
from bson.objectid import ObjectId

class Farmer:
    def __init__(self, phone, name, language='en'):
        self.phone = phone
        self.name = name
        self.language = language
        self.created_at = datetime.utcnow()
    
    def to_dict(self):
        return {
            'phone': self.phone,
            'name': self.name,
            'language': self.language,
            'created_at': self.created_at
        }

class Detection:
    def __init__(self, farmer_id, image_data, prediction):
        self.farmer_id = ObjectId(farmer_id)
        self.image_data = image_data
        self.prediction = prediction
        self.created_at = datetime.utcnow()
        self.is_cured = False
        self.cure_date = None
    
    def to_dict(self):
        return {
            'farmer_id': self.farmer_id,
            'image_data': self.image_data,
            'prediction': self.prediction,
            'created_at': self.created_at,
            'is_cured': self.is_cured,
            'cure_date': self.cure_date
        }
