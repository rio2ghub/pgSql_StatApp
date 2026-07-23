from typing import List, Any

def validate_email(email: str) -> bool:
    """Validate email format"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def format_statistics(data: List[dict]) -> List[dict]:
    """Format statistics data"""
    formatted = []
    for item in data:
        formatted.append({
            'player_name': item.get('player_name', '').upper(),
            'team': item.get('team', '').upper(),
            'goals': int(item.get('goals', 0)),
            'assists': int(item.get('assists', 0))
        })
    return formatted
