import pandas as pd
import numpy as np

class StatAnalyzer:
    """Analyze football player statistics"""
    
    @staticmethod
    def calculate_average_goals(players_data: list) -> float:
        """Calculate average goals across players"""
        if not players_data:
            return 0.0
        return np.mean([p.get('goals', 0) for p in players_data])
    
    @staticmethod
    def calculate_average_assists(players_data: list) -> float:
        """Calculate average assists across players"""
        if not players_data:
            return 0.0
        return np.mean([p.get('assists', 0) for p in players_data])
    
    @staticmethod
    def get_top_scorers(players_data: list, limit: int = 10) -> list:
        """Get top scorers"""
        df = pd.DataFrame(players_data)
        return df.nlargest(limit, 'goals').to_dict('records')
