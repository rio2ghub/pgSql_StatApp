"""
HTML chart generation module.
Converts data from API into interactive HTML charts.
"""

import os
from pathlib import Path
from typing import Dict, List, Any
import logging

logger = logging.getLogger(__name__)


class HTMLChartGenerator:
    """Generate interactive HTML charts from data."""
    
    def __init__(self, output_dir: str = "client/output"):
        """
        Initialize the HTML chart generator.
        
        Args:
            output_dir: Directory to save generated HTML files
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_player_stats_report(self, players_data: List[Dict[str, Any]], 
                                     filename: str = "player_stats_report.html") -> str:
        """
        Generate an HTML report for player statistics.
        
        Args:
            players_data: List of player data dictionaries
            filename: Output HTML filename
            
        Returns:
            Path to the generated HTML file
        """
        output_path = self.output_dir / filename
        
        html_content = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Player Statistics Report</title>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
            <style>
                body { font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }
                .container { max-width: 1200px; margin: 0 auto; background-color: white; padding: 20px; border-radius: 8px; }
                h1 { color: #333; border-bottom: 3px solid #0066cc; padding-bottom: 10px; }
                .chart-container { margin: 30px 0; padding: 15px; background-color: #fafafa; border-radius: 5px; }
                table { width: 100%; border-collapse: collapse; margin: 20px 0; }
                th, td { padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }
                th { background-color: #0066cc; color: white; }
                tr:hover { background-color: #f0f0f0; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>⚽ Player Statistics Report</h1>
                <p>Generated from PostgreSQL database via FastAPI</p>
                <div class="chart-container">
                    <h2>Player Data Table</h2>
                    <table>
                        <thead>
                            <tr>
                                <th>Player ID</th>
                                <th>Name</th>
                                <th>Position</th>
                                <th>Team</th>
                            </tr>
                        </thead>
                        <tbody>
        """
        
        for player in players_data:
            html_content += f"""
                            <tr>
                                <td>{player.get('id', 'N/A')}</td>
                                <td>{player.get('name', 'N/A')}</td>
                                <td>{player.get('position', 'N/A')}</td>
                                <td>{player.get('team', 'N/A')}</td>
                            </tr>
            """
        
        html_content += """
                        </tbody>
                    </table>
                </div>
                <div class="chart-container">
                    <p><small>Generated: """ + str(Path(__file__).parent.parent) + """</small></p>
                </div>
            </div>
        </body>
        </html>
        """
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        logger.info(f"Generated HTML report: {output_path}")
        return str(output_path)
    
    def generate_summary_dashboard(self, summary_data: Dict[str, Any], 
                                   filename: str = "dashboard.html") -> str:
        """
        Generate a summary dashboard HTML file.
        
        Args:
            summary_data: Dictionary containing summary statistics
            filename: Output HTML filename
            
        Returns:
            Path to the generated HTML file
        """
        output_path = self.output_dir / filename
        
        html_content = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Statistics Dashboard</title>
            <meta charset="utf-8">
            <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
            <style>
                body { font-family: Arial, sans-serif; margin: 0; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
                .dashboard { max-width: 1400px; margin: 20px auto; }
                .header { background-color: rgba(255,255,255,0.95); padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                h1 { margin: 0; color: #333; }
                .metrics-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px; margin: 30px 0; }
                .metric-card { background-color: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                .metric-card h3 { margin: 0 0 10px 0; color: #0066cc; }
                .metric-value { font-size: 32px; font-weight: bold; color: #333; }
            </style>
        </head>
        <body>
            <div class="dashboard">
                <div class="header">
                    <h1>📊 Statistics Dashboard</h1>
                    <p>Real-time data visualization from PostgreSQL</p>
                </div>
                <div class="metrics-grid">
                    <div class="metric-card">
                        <h3>Total Records</h3>
                        <div class="metric-value">""" + str(summary_data.get('total_records', 0)) + """</div>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        logger.info(f"Generated dashboard: {output_path}")
        return str(output_path)
