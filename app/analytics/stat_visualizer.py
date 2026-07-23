import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

class StatVisualizer:
    """Visualize football player statistics using Seaborn and save as files"""
    
    @staticmethod
    def plot_goals_distribution(players_data: list, save_path: str = "output/goals_distribution.png"):
        """Plot distribution of goals and save as image"""
        os.makedirs("output", exist_ok=True)
        df = pd.DataFrame(players_data)
        plt.figure(figsize=(10, 6))
        sns.histplot(data=df, x='goals', kde=True, bins=10, color='skyblue')
        plt.title('Distribution of Goals Across Players', fontsize=14, fontweight='bold')
        plt.xlabel('Goals')
        plt.ylabel('Number of Players')
        plt.tight_layout()
        plt.savefig(save_path, dpi=150)
        plt.close()
        return save_path
    
    @staticmethod
    def plot_top_scorers(players_data: list, limit: int = 10, save_path: str = "output/top_scorers.png"):
        """Plot top scorers and save as image"""
        os.makedirs("output", exist_ok=True)
        df = pd.DataFrame(players_data)
        top = df.nlargest(limit, 'goals')
        
        plt.figure(figsize=(12, 6))
        sns.barplot(data=top, y='player_name', x='goals', palette='viridis')
        plt.title(f'Top {limit} Scorers', fontsize=14, fontweight='bold')
        plt.xlabel('Goals')
        plt.ylabel('Player Name')
        plt.tight_layout()
        plt.savefig(save_path, dpi=150)
        plt.close()
        return save_path
    
    @staticmethod
    def plot_goals_vs_assists(players_data: list, save_path: str = "output/goals_vs_assists.png"):
        """Plot goals vs assists scatter plot and save as image"""
        os.makedirs("output", exist_ok=True)
        df = pd.DataFrame(players_data)
        
        plt.figure(figsize=(10, 6))
        sns.scatterplot(data=df, x='goals', y='assists', s=200, alpha=0.6, palette='coolwarm')
        plt.title('Goals vs Assists', fontsize=14, fontweight='bold')
        plt.xlabel('Goals')
        plt.ylabel('Assists')
        plt.tight_layout()
        plt.savefig(save_path, dpi=150)
        plt.close()
        return save_path
    
    @staticmethod
    def plot_team_performance(players_data: list, save_path: str = "output/team_performance.png"):
        """Plot average goals per team and save as image"""
        os.makedirs("output", exist_ok=True)
        df = pd.DataFrame(players_data)
        team_stats = df.groupby('team')[['goals', 'assists']].mean().sort_values('goals', ascending=False)
        
        plt.figure(figsize=(12, 6))
        team_stats['goals'].plot(kind='bar', color='steelblue')
        plt.title('Average Goals per Team', fontsize=14, fontweight='bold')
        plt.xlabel('Team')
        plt.ylabel('Average Goals')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(save_path, dpi=150)
        plt.close()
        return save_path
