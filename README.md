# PostgreSQL Football Stats Application

A data engineering application with three key components:
1. **PostgreSQL Database** - Data engine storing all statistics
2. **FastAPI Server** - RESTful API backend with Uvicorn
3. **Client Application** - Executes queries and generates HTML chart reports

## Project Architecture

```
pgSql_StatApp/
├── app/                          # FastAPI Backend Server
│   ├── __init__.py
│   ├── main.py                  # FastAPI application entry point
│   ├── config.py                # Configuration settings
│   ├── api/                     # API endpoints
│   │   ├── __init__.py
│   │   ├── dependencies.py      # Database dependency injection
│   │   └── endpoints/
│   │       ├── __init__.py
│   │       ├── players.py       # /api/players endpoints
│   │       ├── teams.py         # /api/teams endpoints
│   │       └── matches.py       # /api/matches endpoints
│   ├── database/                # Database layer
│   │   ├── __init__.py
│   │   ├── connection.py        # PostgreSQL connection setup
│   │   ├── session.py           # SQLAlchemy session management
│   │   ├── models.py            # SQLAlchemy ORM models
│   │   └── migrations/          # Alembic database migrations
│   ├── models/                  # Data models (legacy - use database/models.py)
│   │   └── player_stats.py
│   ├── schemas/                 # Pydantic request/response schemas
│   │   ├── __init__.py
│   │   └── player_stats_schema.py
│   ├── analytics/               # Data analysis utilities
│   │   ├── __init__.py
│   │   ├── stat_analyzer.py
│   │   └── stat_visualizer.py
│   └── utils/                   # Helper utilities
│       ├── __init__.py
│       └── helpers.py
│
├── client/                       # Client Application
│   ├── __init__.py
│   ├── main.py                  # Client entry point - orchestrates execution
│   ├── query_executor.py        # APIClient class - queries FastAPI server
│   ├── html_generator.py        # HTMLChartGenerator - generates HTML reports
│   ├── charts/                  # Chart templates
│   │   └── __init__.py
│   └── output/                  # Generated HTML reports directory
│
├── tests/                        # Test suite
│   ├── __init__.py
│   ├── test_api/                # API endpoint tests
│   │   └── __init__.py
│   ├── test_database/           # Database layer tests
│   │   └── __init__.py
│   └── test_client/             # Client functionality tests
│       └── __init__.py
│
├── data/                         # Data files
│   └── sample_data.csv
│
├── requirements.txt             # Python dependencies
├── .env                         # Environment variables (create this)
├── .env.example                 # Example environment variables
└── README.md                    # This file
```

## Key Technologies

- **Backend**: FastAPI, Uvicorn, SQLAlchemy
- **Database**: PostgreSQL
- **Client**: Requests, Plotly/Seaborn for visualization
- **Testing**: Pytest, HTTPx
- **ORM**: SQLAlchemy
- **Migrations**: Alembic

## Component Overview

### 1. PostgreSQL Database (Data Engine)
- Central repository for all player, team, match, and statistics data
- Schema includes: Players, Teams, PlayerStats, Matches tables
- Managed via SQLAlchemy ORM models

### 2. FastAPI Server (Backend)
- RESTful API endpoints for data access
- Built with FastAPI framework
- Served with Uvicorn ASGI server
- Endpoints:
  - `GET /api/players` - List all players
  - `GET /api/players/{id}/stats` - Player statistics
  - `GET /api/teams` - List all teams
  - `GET /api/matches` - List all matches

### 3. Client Application (Frontend/Report Generator)
- Queries data from FastAPI endpoints
- Generates interactive HTML chart reports
- Outputs reports to `client/output/` directory
- Can be scheduled or run on-demand

## Setup Instructions

### Prerequisites
- Python 3.9+
- PostgreSQL 12+
- Git

### 1. Clone and Setup Environment

```bash
cd pgSql_StatApp
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```bash
# Copy example to create .env file
cp .env.example .env

# Edit .env with your PostgreSQL credentials
# Example .env:
DATABASE_URL=postgresql://user:password@localhost:5432/stats_db
SQLALCHEMY_ECHO=False
API_HOST=0.0.0.0
API_PORT=8000
```

## Running the Application

### Start FastAPI Server

```bash
# Development mode with auto-reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Production mode
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

The API will be available at: `http://localhost:8000`
Interactive API docs: `http://localhost:8000/docs`

### Run Client to Generate Reports

```bash
# Navigate to project root and run:
python client/main.py

# Or with module syntax:
python -m client.main
```

Generated reports will be saved to `client/output/`:
- `player_stats_report.html` - Detailed player statistics report
- `dashboard.html` - Summary statistics dashboard

## API Endpoints (FastAPI)

### Players
- `GET /api/players` - Get all players
- `GET /api/players/{player_id}` - Get specific player
- `GET /api/players/{player_id}/stats` - Get player statistics
- `POST /api/players` - Create new player
- `PUT /api/players/{player_id}` - Update player
- `DELETE /api/players/{player_id}` - Delete player

### Teams
- `GET /api/teams` - Get all teams
- `GET /api/teams/{team_id}` - Get specific team
- `POST /api/teams` - Create new team

### Matches
- `GET /api/matches` - Get all matches
- `POST /api/matches` - Create new match

## Testing

```bash
# Run all tests
pytest

# Run specific test suite
pytest tests/test_api/
pytest tests/test_database/
pytest tests/test_client/

# Run with coverage
pytest --cov=app --cov=client
```

## Development Workflow

1. **Database Design**: Modify models in `app/database/models.py`
2. **API Development**: Add endpoints in `app/api/endpoints/`
3. **Client Features**: Update `client/query_executor.py` and `client/html_generator.py`
4. **Testing**: Add tests in appropriate `tests/` subdirectories
5. **Database Migrations**: Use Alembic for production schema changes

## Troubleshooting

### PostgreSQL Connection Issues
- Ensure PostgreSQL service is running
- Check `DATABASE_URL` in `.env` file
- Verify username and password

### FastAPI Server Won't Start
- Check port 8000 is available: `netstat -an | grep 8000`
- Ensure all dependencies installed: `pip install -r requirements.txt`

### Client Can't Connect to API
- Verify FastAPI server is running on `http://localhost:8000`
- Check firewall settings
- Review logs for specific error messages

## Usage

### Basic Usage
```bash
python -m app.main
```

## Output Files

All generated reports are saved in the `output/` directory:
- **stats_report.html** - Main statistics report
- **PNG charts** - Statistical visualizations

## License

MIT

