"""
Players API endpoints.
Handles CRUD operations for player data.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database.session import get_db
from app.database.models import Player, Team
import logging
from sqlalchemy.exc import ProgrammingError
from sqlalchemy import text

router = APIRouter()


@router.get("/top-scorers", response_model=List[dict])
async def get_top_scorers(limit: int = 10, db: Session = Depends(get_db)):
    """Return top scorers derived from eu_football_performance."""
    try:
        sql = text(
            "SELECT player_name, SUM(goals) AS goals, COUNT(*) AS matches "
            "FROM eu_football_performance "
            "GROUP BY player_name "
            "ORDER BY goals DESC "
            "LIMIT :limit"
        )
        rows = db.execute(sql, {"limit": limit}).all()
        return [{"player_name": r[0], "goals": int(r[1]), "matches": int(r[2])} for r in rows]
    except Exception:
        logging.getLogger(__name__).warning('top-scorers query failed')
        return []


@router.get("/", response_model=List[dict])
async def get_all_players(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieve all players from the database.
    
    Args:
        skip: Number of records to skip (pagination)
        limit: Maximum number of records to return
        db: Database session
        
    Returns:
        List of player records
    """
    # Primary: derive players from eu_football_performance table (read-only canonical source)
    try:
        sql = text("SELECT DISTINCT player_name AS name, player_team AS team, position FROM eu_football_performance ORDER BY player_name LIMIT :limit OFFSET :skip")
        rows = db.execute(sql, {"limit": limit, "skip": skip}).all()
        return [{"name": r[0], "team": r[1], "position": r[2]} for r in rows]
    except Exception:
        logging.getLogger(__name__).warning('Failed to derive players from eu_football_performance')
        # Fallback: attempt to read from players table if present
        try:
            players = db.query(Player).offset(skip).limit(limit).all()
            return [
                {
                    "id": p.id,
                    "name": p.name,
                    "position": p.position,
                    "team": p.team.name if p.team else None,
                    "jersey_number": p.jersey_number
                }
                for p in players
            ]
        except Exception:
            return []
    return [
        {
            "id": p.id,
            "name": p.name,
            "position": p.position,
            "team": p.team.name if p.team else None,
            "jersey_number": p.jersey_number
        }
        for p in players
    ]


@router.get("/{player_id}", response_model=dict)
async def get_player(player_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific player by ID.
    
    Args:
        player_id: The player's ID
        db: Database session
        
    Returns:
        Player data
        
    Raises:
        HTTPException: If player not found
    """
    try:
        player = db.query(Player).filter(Player.id == player_id).first()
    except ProgrammingError:
        logging.getLogger(__name__).warning('players table missing or query failed')
        raise HTTPException(status_code=404, detail="Player not found")
    if not player:
        raise HTTPException(status_code=404, detail="Player not found")
    
    return {
        "id": player.id,
        "name": player.name,
        "position": player.position,
        "team": player.team.name if player.team else None,
        "jersey_number": player.jersey_number
    }


@router.get("/{player_id}/stats", response_model=dict)
async def get_player_stats(player_id: int, db: Session = Depends(get_db)):
    """
    Retrieve statistics for a specific player.
    
    Args:
        player_id: The player's ID
        db: Database session
        
    Returns:
        Player statistics
        
    Raises:
        HTTPException: If player not found
    """
    try:
        player = db.query(Player).filter(Player.id == player_id).first()
    except ProgrammingError:
        logging.getLogger(__name__).warning('players/player_stats table missing or query failed')
        raise HTTPException(status_code=404, detail="Player not found")

    if not player:
        raise HTTPException(status_code=404, detail="Player not found")
    
    stats = player.stats[0] if player.stats else None
    
    if not stats:
        return {
            "player_id": player_id,
            "player_name": player.name,
            "message": "No statistics available"
        }
    
    return {
        "player_id": player.id,
        "player_name": player.name,
        "goals": stats.goals,
        "assists": stats.assists,
        "matches_played": stats.matches_played,
        "yellow_cards": stats.yellow_cards,
        "red_cards": stats.red_cards,
        "pass_accuracy": stats.pass_accuracy,
        "season": stats.season
    }


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_player(
    name: str,
    position: str = None,
    team_id: int = None,
    jersey_number: int = None,
    db: Session = Depends(get_db)
):
    """
    Create a new player record.
    
    Args:
        name: Player's name
        position: Player's position
        team_id: Team ID
        jersey_number: Jersey number
        db: Database session
        
    Returns:
        Created player data
    """
    player = Player(
        name=name,
        position=position,
        team_id=team_id,
        jersey_number=jersey_number
    )
    db.add(player)
    db.commit()
    db.refresh(player)
    
    return {
        "id": player.id,
        "name": player.name,
        "position": player.position,
        "message": "Player created successfully"
    }
