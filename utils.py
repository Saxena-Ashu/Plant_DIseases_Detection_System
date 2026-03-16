import os
import requests
import logging
from googletrans import Translator
import requests
from bs4 import BeautifulSoup
import yt_dlp


def translate_text(text, target_language='hi'):
    """Translate text using Google Translate"""
    if not text or target_language == 'en':
        return text
    
    try:
        translator = Translator()
        translated = translator.translate(text, dest=target_language)
        return translated.text
    except Exception as e:
        logging.error(f"Translation error: {e}")
        return text



def get_youtube_videos(disease_name, max_results=3):
    """
    Fetch only embeddable YouTube videos without API key using yt_dlp.
    """
    try:
        search_query = f"{disease_name} disease treatment in plants"
        ydl_opts = {
            "quiet": True,
            "extract_flat": True,
            "skip_download": True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            url = f"ytsearch{max_results * 2}:{search_query}"
            info = ydl.extract_info(url, download=False)

        videos = []
        if "entries" in info:
            for entry in info["entries"]:
                if entry.get("ie_key") == "Youtube" and entry.get("id"):
                    # Check for embeddable videos
                    if entry.get("duration") and entry.get("url"):
                        video_id = entry["id"]
                        videos.append({
                            "title": entry.get("title", "Watch Video"),
                            "thumbnail": f"https://img.youtube.com/vi/{video_id}/mqdefault.jpg",
                            "video_url": f"https://www.youtube.com/embed/{video_id}"
                        })
                        if len(videos) >= max_results:
                            break

        return videos

    except Exception as e:
        print(f"Error fetching YouTube videos: {e}")
        return []


def get_iffco_recommendations(disease_name):
    """Get IFFCO fertilizer and chemical recommendations (smarter version)"""
    
    # IFFCO product recommendations based on disease type
    recommendations = {
        'scab': {
            'fertilizers': ['IFFCO Urea', 'IFFCO DAP', 'IFFCO Potash'],
            'chemicals': ['IFFCO Copper Sulfate', 'IFFCO Mancozeb'],
            'dosage': '2-3 grams per liter of water',
            'application': 'Spray during early morning or evening'
        },
        'rot': {
            'fertilizers': ['IFFCO NPK 19:19:19', 'IFFCO Zinc Sulfate'],
            'chemicals': ['IFFCO Copper Oxychloride', 'IFFCO Carbendazim'],
            'dosage': '1-2 grams per liter of water',
            'application': 'Apply at 15-day intervals'
        },
        'rust': {
            'fertilizers': ['IFFCO Potash', 'IFFCO Boron'],
            'chemicals': ['IFFCO Propiconazole', 'IFFCO Tebuconazole'],
            'dosage': '0.5-1 ml per liter of water',
            'application': 'Spray before disease onset'
        },
        'blight': {
            'fertilizers': ['IFFCO NPK 12:32:16', 'IFFCO Calcium'],
            'chemicals': ['IFFCO Metalaxyl', 'IFFCO Chlorothalonil'],
            'dosage': '2-2.5 grams per liter of water',
            'application': 'Weekly application during disease season'
        },
        'mildew': {
            'fertilizers': ['IFFCO Sulfur', 'IFFCO Potassium Sulfate'],
            'chemicals': ['IFFCO Sulfur 80% WP', 'IFFCO Azoxystrobin'],
            'dosage': '3-4 grams per liter of water',
            'application': 'Preventive spray every 10 days'
        },
        'spot': {
            'fertilizers': ['IFFCO NPK 20:20:20', 'IFFCO Magnesium Sulfate'],
            'chemicals': ['IFFCO Copper Hydroxide', 'IFFCO Streptomycin'],
            'dosage': '2 grams per liter of water',
            'application': 'Apply at first sign of disease'
        },
        'virus': {
            'fertilizers': ['IFFCO Micronutrient Mix', 'IFFCO Potash'],
            'chemicals': ['IFFCO Imidacloprid (for vector control)', 'IFFCO Neem Oil'],
            'dosage': '1-1.5 ml per liter of water',
            'application': 'Control insect vectors, remove infected plants'
        },
        'mold': {
            'fertilizers': ['IFFCO Calcium Nitrate', 'IFFCO Potash'],
            'chemicals': ['IFFCO Copper Sulfate', 'IFFCO Mancozeb'],
            'dosage': '2-3 grams per liter of water',
            'application': 'Improve ventilation, reduce humidity'
        },
        'healthy': {
            'fertilizers': ['IFFCO NPK 19:19:19', 'IFFCO Micronutrient Mix'],
            'chemicals': ['IFFCO Neem Oil (preventive)', 'IFFCO Humic Acid'],
            'dosage': 'As per soil test recommendations',
            'application': 'Regular balanced nutrition program'
        }
    }

    # Smarter keyword detection mapping
    keyword_map = {
        'scab': ['scab'],
        'rot': ['rot', 'black rot', 'fruit rot', 'stem rot', 'wilt', 'decay'],
        'rust': ['rust', 'brown rust'],
        'blight': ['blight', 'early blight', 'late blight', 'leaf blight'],
        'mildew': ['mildew', 'powdery', 'downy'],
        'spot': ['spot', 'leaf spot', 'target spot', 'septoria'],
        'virus': ['virus', 'mosaic', 'curl', 'yellow leaf', 'leaf curl'],
        'mold': ['mold', 'fungus', 'fungal', 'leaf mold'],
        'healthy': ['healthy', 'normal']
    }

    disease_lower = disease_name.lower()

    for key, keywords in keyword_map.items():
        if any(word in disease_lower for word in keywords):
            return recommendations[key]

    # Default recommendation
    return recommendations['healthy']


def format_disease_name(raw_disease):
    """Format disease name for better readability"""
    return raw_disease.replace('_', ' ').replace('(', '').replace(')', '').title()

def get_disease_severity(confidence):
    """Get disease severity based on confidence score"""
    if confidence >= 0.9:
        return "High"
    elif confidence >= 0.7:
        return "Medium"
    elif confidence >= 0.5:
        return "Low"
    else:
        return "Uncertain"
