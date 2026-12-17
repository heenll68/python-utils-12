import json
import os
from typing import List, Dict, Any

def save_click_profile(filepath: str, clicks: List[Dict[str, Any]]) -> bool:
    """
    Saves a list of click coordinate dictionaries to a JSON file.
    Each click should contain 'x', 'y', and 'delay'.
    """
    try:
        directory = os.path.dirname(filepath)
        if directory:
            os.makedirs(directory, exist_ok=True)
            
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(clicks, f, indent=4)
        return True
    except (IOError, TypeError):
        # Returns false if the file cannot be written or data is not serializable
        return False

def load_click_profile(filepath: str) -> List[Dict[str, Any]]:
    """
    Loads click coordinates from a JSON file.
    Returns an empty list if file not found or content is invalid.
    """
    if not os.path.exists(filepath):
        return []

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        if isinstance(data, list) and all(isinstance(i, dict) for i in data):
            return data
        return []
    except (json.JSONDecodeError, IOError):
        return []

def format_click_data(x: int, y: int, delay: float) -> Dict[str, Any]:
    """
    Standardizes the click data format for consistency across the application.
    """
    return {
        "x": int(x),
        "y": int(y),
        "delay": round(float(delay), 3)
    }