from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class PlayerStatsBase(BaseModel):
    player_name: str
    team: str
    matches_played: int
    goals: int
    assists: int
    pass_accuracy: float

class PlayerStatsCreate(PlayerStatsBase):
    pass

class PlayerStats(PlayerStatsBase):
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True
