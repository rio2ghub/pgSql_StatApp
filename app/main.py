"""
FastAPI application entry point.
This is the main server application serving the football statistics API.

Run with: uvicorn app.main:app --reload
"""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database.connection import engine
from app.database.models import Base

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events.
    """
    # Startup
    logger.info("🚀 FastAPI Application Starting...")
    try:
        # Create database tables only when explicitly allowed
        if settings.initialize_db:
            Base.metadata.create_all(bind=engine)
            logger.info("✅ Database tables initialized")
        else:
            logger.info("ℹ️ Skipping database table creation (initialize_db=False)")
    except Exception as e:
        logger.error(f"❌ Failed to initialize database: {e}")
    
    yield
    
    # Shutdown
    logger.info("🛑 FastAPI Application Shutting Down...")


# Create FastAPI application
app = FastAPI(
    title=settings.api_title,
    description=settings.api_description,
    version=settings.api_version,
    lifespan=lifespan
)

# Configure CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint
@app.get("/health", status_code=status.HTTP_200_OK, tags=["Health"])
async def health_check():
    """
    Health check endpoint to verify API is running.
    
    Returns:
        dict: Status of the API
    """
    return {
        "status": "healthy",
        "service": settings.api_title,
        "version": settings.api_version
    }


# Root endpoint
@app.get("/", tags=["Root"])
async def read_root():
    """
    Root endpoint with API information.
    
    Returns:
        dict: API information and documentation links
    """
    return {
        "title": settings.api_title,
        "version": settings.api_version,
        "description": settings.api_description,
        "docs": "/docs",
        "endpoints": {
            "health": "/health",
            "players": "/api/players",
            "teams": "/api/teams",
            "matches": "/api/matches"
        }
    }


# Import and include API routers
# These will be created in the endpoints files
from app.api.endpoints import players, teams, matches
from app.api.endpoints import stats
from app.api.endpoints import data

app.include_router(players.router, prefix="/api/players", tags=["Players"])
app.include_router(teams.router, prefix="/api/teams", tags=["Teams"])
app.include_router(matches.router, prefix="/api/matches", tags=["Matches"])
app.include_router(stats.router, prefix="/stats", tags=["Stats"])
app.include_router(data.router, prefix="/api/data", tags=["Data"])


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug,
        log_level="info"
    )

def load_player_stats(csv_file: str = "data/sample_data.csv") -> list:
    """Load player statistics from CSV file"""
    players = []
    if os.path.exists(csv_file):
        with open(csv_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                player = {
                    'player_name': row['player_name'],
                    'team': row['team'],
                    'matches_played': int(row['matches_played']),
                    'goals': int(row['goals']),
                    'assists': int(row['assists']),
                    'pass_accuracy': float(row['pass_accuracy'])
                }
                players.append(player)
    return players

def generate_html_report(players: list, output_file: str = "output/stats_report.html"):
    """Generate HTML report with statistics and visualizations"""
    os.makedirs("output", exist_ok=True)
    
    # Calculate statistics
    avg_goals = StatAnalyzer.calculate_average_goals(players)
    avg_assists = StatAnalyzer.calculate_average_assists(players)
    top_scorers = StatAnalyzer.get_top_scorers(players, limit=5)
    
    # Generate HTML
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Football Stats Report</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 20px;
                background-color: #f5f5f5;
            }}
            .container {{
                max-width: 1200px;
                margin: 0 auto;
                background-color: white;
                padding: 20px;
                border-radius: 8px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }}
            h1 {{
                color: #333;
                border-bottom: 3px solid #2c3e50;
                padding-bottom: 10px;
            }}
            h2 {{
                color: #2c3e50;
                margin-top: 30px;
            }}
            .stats-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 20px;
                margin: 20px 0;
            }}
            .stat-card {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 20px;
                border-radius: 8px;
                text-align: center;
            }}
            .stat-value {{
                font-size: 32px;
                font-weight: bold;
                margin: 10px 0;
            }}
            .stat-label {{
                font-size: 14px;
                opacity: 0.9;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin: 20px 0;
            }}
            th {{
                background-color: #2c3e50;
                color: white;
                padding: 12px;
                text-align: left;
            }}
            td {{
                padding: 12px;
                border-bottom: 1px solid #ddd;
            }}
            tr:hover {{
                background-color: #f9f9f9;
            }}
            .timestamp {{
                text-align: right;
                color: #666;
                font-size: 12px;
                margin-top: 20px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>⚽ Football Player Statistics Report</h1>
            
            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-label">Total Players</div>
                    <div class="stat-value">{len(players)}</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">Average Goals</div>
                    <div class="stat-value">{avg_goals:.2f}</div>
                </div>
                <div class="stat-card">
                    <div class="stat-label">Average Assists</div>
                    <div class="stat-value">{avg_assists:.2f}</div>
                </div>
            </div>
            
            <h2>Top 5 Scorers</h2>
            <table>
                <thead>
                    <tr>
                        <th>Player Name</th>
                        <th>Team</th>
                        <th>Goals</th>
                        <th>Assists</th>
                        <th>Pass Accuracy (%)</th>
                    </tr>
                </thead>
                <tbody>
    """
    
    for player in top_scorers:
        html_content += f"""
                    <tr>
                        <td>{player['player_name']}</td>
                        <td>{player['team']}</td>
                        <td><strong>{player['goals']}</strong></td>
                        <td>{player['assists']}</td>
                        <td>{player['pass_accuracy']:.1f}</td>
                    </tr>
        """
    
    html_content += """
                </tbody>
            </table>
            
            <h2>All Players Statistics</h2>
            <table>
                <thead>
                    <tr>
                        <th>Player Name</th>
                        <th>Team</th>
                        <th>Matches Played</th>
                        <th>Goals</th>
                        <th>Assists</th>
                        <th>Pass Accuracy (%)</th>
                    </tr>
                </thead>
                <tbody>
    """
    
    for player in players:
        html_content += f"""
                    <tr>
                        <td>{player['player_name']}</td>
                        <td>{player['team']}</td>
                        <td>{player['matches_played']}</td>
                        <td>{player['goals']}</td>
                        <td>{player['assists']}</td>
                        <td>{player['pass_accuracy']:.1f}</td>
                    </tr>
        """
    
    html_content += f"""
                </tbody>
            </table>
            
            <div class="timestamp">
                Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            </div>
        </div>
    </body>
    </html>
    """
    
    # Write to file
    with open(output_file, 'w') as f:
        f.write(html_content)
    
    print(f"✅ Report generated: {output_file}")

if __name__ == "__main__":
    # Load data
    players = load_player_stats()
    
    if players:
        # Generate HTML report
        generate_html_report(players)
        print(f"📊 Processed {len(players)} players")
    else:
        print("❌ No player data found")
