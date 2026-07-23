"""
Data endpoint for raw `eu_football_performance` table.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from sqlalchemy import text
import logging

from app.database.session import get_db

router = APIRouter()


@router.get("/", response_model=List[dict])
def get_performance_rows(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Return rows from eu_football_performance table (read-only)."""
    try:
        sql = text(f"SELECT * FROM eu_football_performance ORDER BY match_date DESC NULLS LAST LIMIT :limit OFFSET :skip")
        rows = db.execute(sql, {"limit": limit, "skip": skip}).mappings().all()
        return [dict(r) for r in rows]
    except Exception as e:
        logging.getLogger(__name__).warning(f"eu_football_performance query failed: {e}")
        raise HTTPException(status_code=404, detail="Data not available")
