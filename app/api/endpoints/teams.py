"""
Teams API endpoints.
Handles CRUD operations for team data.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database.session import get_db
from app.database.models import Team
import logging
from sqlalchemy.exc import ProgrammingError

router = APIRouter()


@router.get("/", response_model=List[dict])
async def get_all_teams(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieve all teams from the database.
    
    Args:
        skip: Number of records to skip (pagination)
        limit: Maximum number of records to return
        db: Database session
        
    Returns:
        List of team records
    """
    try:
        teams = db.query(Team).offset(skip).limit(limit).all()
    except ProgrammingError:
        logging.getLogger(__name__).warning('teams table missing or query failed')
        return []
    return [
        {
            "id": t.id,
            "name": t.name,
            "city": t.city,
            "country": t.country,
            "founded_year": t.founded_year,
            "players_count": len(t.players) if t.players else 0
        }
        for t in teams
    ]


@router.get("/{team_id}", response_model=dict)
async def get_team(team_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific team by ID.
    
    Args:
        team_id: The team's ID
        db: Database session
        
    Returns:
        Team data
        
    Raises:
        HTTPException: If team not found
    """
    try:
        team = db.query(Team).filter(Team.id == team_id).first()
    except ProgrammingError:
        logging.getLogger(__name__).warning('teams table missing or query failed')
        raise HTTPException(status_code=404, detail="Team not found")
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    return {
        "id": team.id,
        "name": team.name,
        "city": team.city,
        "country": team.country,
        "founded_year": team.founded_year,
        "players_count": len(team.players) if team.players else 0
    }


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_team(
    name: str,
    city: str = None,
    country: str = None,
    founded_year: int = None,
    db: Session = Depends(get_db)
):
    """
    Create a new team record.
    
    Args:
        name: Team's name
        city: City name
        country: Country name
        founded_year: Year founded
        db: Database session
        
    Returns:
        Created team data
    """
    # Check if team already exists
    existing = db.query(Team).filter(Team.name == name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Team already exists")
    
    team = Team(
        name=name,
        city=city,
        country=country,
        founded_year=founded_year
    )
    db.add(team)
    db.commit()
    db.refresh(team)
    
    return {
        "id": team.id,
        "name": team.name,
        "city": team.city,
        "country": team.country,
        "message": "Team created successfully"
    }
