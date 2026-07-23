"""
Client main module for executing queries and generating HTML reports.
This client communicates with the FastAPI server and generates HTML charts.
"""

import logging
from pathlib import Path
from query_executor import APIClient
from html_generator import HTMLChartGenerator

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Main client execution function."""
    try:
        # Initialize API client
        logger.info("Initializing API Client...")
        api_client = APIClient(base_url="http://localhost:8000")
        
        # Initialize HTML chart generator
        logger.info("Initializing HTML Chart Generator...")
        chart_generator = HTMLChartGenerator(output_dir="client/output")
        
        # Fetch data from API
        logger.info("Fetching player data from API...")
        players = api_client.get_players()
        logger.info(f"Retrieved {len(players)} players")
        
        # Generate HTML report
        logger.info("Generating HTML reports...")
        report_path = chart_generator.generate_player_stats_report(players)
        logger.info(f"Player stats report generated: {report_path}")
        
        # Generate summary dashboard
        summary_data = {"total_records": len(players)}
        dashboard_path = chart_generator.generate_summary_dashboard(summary_data)
        logger.info(f"Dashboard generated: {dashboard_path}")
        
        logger.info("Client execution completed successfully!")
        print(f"\n✅ Reports generated:")
        print(f"   - {report_path}")
        print(f"   - {dashboard_path}")
        
        api_client.close()
        
    except Exception as e:
        logger.error(f"Error during client execution: {e}", exc_info=True)
        raise


if __name__ == "__main__":
    main()
