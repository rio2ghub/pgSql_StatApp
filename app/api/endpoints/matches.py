"""
Matches API endpoints.
Handles CRUD operations for match data.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from app.database.session import get_db
from app.database.models import Match
import logging
from sqlalchemy.exc import ProgrammingError

router = APIRouter()


@router.get("/", response_model=List[dict])
async def get_all_matches(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieve all matches from the database.
    
    Args:
        skip: Number of records to skip (pagination)
        limit: Maximum number of records to return
        db: Database session
        
    Returns:
        List of match records
    """
    try:
        matches = db.query(Match).offset(skip).limit(limit).all()
    except ProgrammingError:
        logging.getLogger(__name__).warning('matches table missing or query failed')
        return []
    return [
        {
            "id": m.id,
            "home_team_id": m.home_team_id,
            "away_team_id": m.away_team_id,
            "match_date": m.match_date.isoformat() if m.match_date else None,
            "home_goals": m.home_goals,
            "away_goals": m.away_goals,
            "venue": m.venue
        }
        for m in matches
    ]


@router.get("/{match_id}", response_model=dict)
async def get_match(match_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific match by ID.
    
    Args:
        match_id: The match's ID
        db: Database session
        
    Returns:
        Match data
        
    Raises:
        HTTPException: If match not found
    """
    try:
        match = db.query(Match).filter(Match.id == match_id).first()
    except ProgrammingError:
        logging.getLogger(__name__).warning('matches table missing or query failed')
        raise HTTPException(status_code=404, detail="Match not found")
    if not match:
        raise HTTPException(status_code=404, detail="Match not found")
    
    return {
        "id": match.id,
        "home_team_id": match.home_team_id,
        "away_team_id": match.away_team_id,
        "match_date": match.match_date.isoformat() if match.match_date else None,
        "home_goals": match.home_goals,
        "away_goals": match.away_goals,
        "venue": match.venue
    }


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_match(
    home_team_id: int,
    away_team_id: int,
    match_date: datetime,
    home_goals: int = 0,
    away_goals: int = 0,
    venue: str = None,
    db: Session = Depends(get_db)
):
    """
    Create a new match record.
    
    Args:
        home_team_id: Home team ID
        away_team_id: Away team ID
        match_date: Date of the match
        home_goals: Goals scored by home team
        away_goals: Goals scored by away team
        venue: Match venue
        db: Database session
        
    Returns:
        Created match data
    """
    match = Match(
        home_team_id=home_team_id,
        away_team_id=away_team_id,
        match_date=match_date,
        home_goals=home_goals,
        away_goals=away_goals,
        venue=venue
    )
    db.add(match)
    db.commit()
    db.refresh(match)
    
    return {
        "id": match.id,
        "home_team_id": match.home_team_id,
        "away_team_id": match.away_team_id,
        "home_goals": match.home_goals,
        "away_goals": match.away_goals,
        "message": "Match created successfully"
    }
