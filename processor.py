import json
import os
from typing import Dict, Any, Optional

def load_click_profile(filepath: str) -> Dict[str, Any]:
    """Loads autoclicker configuration from JSON file."""
    if not os.path.exists(filepath):
        return {"interval": 0.1, "button": "left", "repeats": 0}
    
    with open(filepath, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_click_profile(filepath: str, data: Dict[str, Any]) -> bool:
    """Persists autoclicker settings to disk."""
    try:
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=4)
        return True
    except IOError:
        return False

def validate_profile_data(data: Dict[str, Any]) -> bool:
    """Ensures configuration values are within safe bounds."""
    required = ['interval', 'button']
    if not all(k in data for k in required):
        return False
    
    # Validate click interval range
    if not isinstance(data['interval'], (int, float)) or data['interval'] < 0.01:
        return False
        
    return data['button'] in ['left', 'right', 'middle']

def format_click_stats(clicks: int, duration: float) -> str:
    """Generates string summary for console output."""
    cps = clicks / duration if duration > 0 else 0
    return f"Total Clicks: {clicks} | Avg Speed: {cps:.2f} cps"