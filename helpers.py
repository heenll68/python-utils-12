import json
import os
from typing import List, Dict, Union

def validate_click_data(data: Dict[str, Union[int, float]]) -> bool:
    """Ensures click data contains required numeric fields with non-negative values."""
    required = ("x", "y", "delay")
    try:
        return all(k in data and isinstance(data[k], (int, float)) and data[k] >= 0 for k in required)
    except (TypeError, KeyError):
        return False

def load_sequence(file_path: str) -> List[Dict[str, Union[int, float]]]:
    """
    Reads click sequences from a local JSON file.
    Returns a list of validated click dictionaries.
    """
    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
            if not isinstance(raw_data, list):
                return []
            return [item for item in raw_data if validate_click_data(item)]
    except (json.JSONDecodeError, IOError):
        return []

def save_sequence(file_path: str, sequence: List[Dict[str, Union[int, float]]]) -> bool:
    """
    Persists click sequences to a JSON file for later playback.
    Returns True if the save operation was successful.
    """
    try:
        # Ensure we only save valid click points
        clean_sequence = [item for item in sequence if validate_click_data(item)]
        
        directory = os.path.dirname(file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
            
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(clean_sequence, f, indent=4)
        return True
    except (IOError, TypeError, OSError):
        return False

def calculate_total_time(sequence: List[Dict[str, Union[int, float]]]) -> float:
    """Calculates total duration of the click sequence in seconds."""
    return sum(item.get('delay', 0) for item in sequence)