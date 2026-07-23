"""
Analytics endpoints: league table and player form.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.database.session import get_db
from app.database.models import Team, Match, Player, PlayerStats
from sqlalchemy import text

router = APIRouter()


@router.get("/league_table", response_model=List[dict])
def league_table(db: Session = Depends(get_db)):
    """Compute league standings from `matches` table.

    Returns a list of teams with played, wins, draws, losses, goals_for, goals_against,
    goal_difference and points ordered by points desc.
    """
    sql = text(
        """
        SELECT t.id AS team_id, t.name AS team_name,
               SUM(t2.played) AS played,
               SUM(t2.wins) AS wins,
               SUM(t2.draws) AS draws,
               SUM(t2.losses) AS losses,
               SUM(t2.goals_for) AS goals_for,
               SUM(t2.goals_against) AS goals_against,
               SUM(t2.goals_for) - SUM(t2.goals_against) AS goal_difference,
               SUM(t2.points) AS points
        FROM teams t
        LEFT JOIN (
          SELECT home_team_id AS team_id, 1 AS played,
                 CASE WHEN home_goals>away_goals THEN 1 ELSE 0 END AS wins,
                 CASE WHEN home_goals=away_goals THEN 1 ELSE 0 END AS draws,
                 CASE WHEN home_goals<away_goals THEN 1 ELSE 0 END AS losses,
                 home_goals AS goals_for, away_goals AS goals_against,
                 CASE WHEN home_goals>away_goals THEN 3 WHEN home_goals=away_goals THEN 1 ELSE 0 END AS points
          FROM matches
          UNION ALL
          SELECT away_team_id AS team_id, 1 AS played,
                 CASE WHEN away_goals>home_goals THEN 1 ELSE 0 END AS wins,
                 CASE WHEN away_goals=home_goals THEN 1 ELSE 0 END AS draws,
                 CASE WHEN away_goals<home_goals THEN 1 ELSE 0 END AS losses,
                 away_goals AS goals_for, home_goals AS goals_against,
                 CASE WHEN away_goals>home_goals THEN 3 WHEN away_goals=home_goals THEN 1 ELSE 0 END AS points
          FROM matches
        ) t2 ON t.id = t2.team_id
        GROUP BY t.id, t.name
        ORDER BY points DESC NULLS LAST, goal_difference DESC NULLS LAST, goals_for DESC NULLS LAST
        """
    )

    try:
        result = db.execute(sql).mappings().all()
        return [dict(row) for row in result]
    except Exception:
        # If matches or teams table missing, return empty standings
        import logging
        logging.getLogger(__name__).warning('league_table query failed, returning empty list')
        return []


@router.get("/player_form", response_model=List[dict])
def player_form(limit: int = 20, db: Session = Depends(get_db)):
    """Return recent form metrics for players.

    For each player this returns the latest stats row and a simple goals-per-match metric.
    If a previous stats row exists, also returns percent change in goals per match.
    """
    try:
        players = db.query(Player).all()
    except Exception:
        import logging
        logging.getLogger(__name__).warning('player_form query failed, returning empty list')
        return []
    out = []
    for p in players:
        stats_rows = db.query(PlayerStats).filter(PlayerStats.player_id == p.id).order_by(PlayerStats.created_at.desc()).limit(2).all()
        latest = stats_rows[0] if stats_rows else None
        prev = stats_rows[1] if len(stats_rows) > 1 else None

        if not latest:
            continue

        def gpm(s):
            try:
                return (s.goals / s.matches_played) if s.matches_played and s.matches_played > 0 else 0.0
            except Exception:
                return 0.0

        latest_gpm = gpm(latest)
        prev_gpm = gpm(prev) if prev else None
        change_pct = None
        if prev and prev_gpm is not None and prev_gpm != 0:
            change_pct = (latest_gpm - prev_gpm) / prev_gpm * 100.0

        out.append({
            "player_id": p.id,
            "player_name": p.name,
            "team": p.team.name if p.team else None,
            "matches_played": latest.matches_played,
            "goals": latest.goals,
            "assists": latest.assists,
            "pass_accuracy": latest.pass_accuracy,
            "goals_per_match": round(latest_gpm, 3),
            "goals_per_match_change_pct": round(change_pct, 2) if change_pct is not None else None,
            "season": latest.season
        })

    # sort by goals_per_match desc
    out.sort(key=lambda x: x.get("goals_per_match", 0), reverse=True)
    return out[:limit]
