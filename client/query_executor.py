"""
Query executor module to communicate with the FastAPI server.
Sends requests to API endpoints and retrieves data.
"""

import requests
import json
from typing import Dict, List, Any
import logging

logger = logging.getLogger(__name__)


class APIClient:
    """Client for communicating with the FastAPI server."""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        """
        Initialize the API client.
        
        Args:
            base_url: The base URL of the FastAPI server
        """
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
    
    def get_players(self) -> List[Dict[str, Any]]:
        """Fetch all players from the API."""
        try:
            response = self.session.get(f"{self.base_url}/api/players")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch players: {e}")
            raise
    
    def get_player_stats(self, player_id: int) -> Dict[str, Any]:
        """Fetch statistics for a specific player."""
        try:
            response = self.session.get(f"{self.base_url}/api/players/{player_id}/stats")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch stats for player {player_id}: {e}")
            raise
    
    def get_teams(self) -> List[Dict[str, Any]]:
        """Fetch all teams from the API."""
        try:
            response = self.session.get(f"{self.base_url}/api/teams")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch teams: {e}")
            raise
    
    def get_matches(self) -> List[Dict[str, Any]]:
        """Fetch all matches from the API."""
        try:
            response = self.session.get(f"{self.base_url}/api/matches")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch matches: {e}")
            raise
    
    def close(self):
        """Close the session."""
        self.session.close()
