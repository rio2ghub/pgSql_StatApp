from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class PlayerStats(Base):
    __tablename__ = "player_stats"
    
    id = Column(Integer, primary_key=True, index=True)
    player_name = Column(String, index=True)
    team = Column(String, index=True)
    matches_played = Column(Integer)
    goals = Column(Integer)
    assists = Column(Integer)
    pass_accuracy = Column(Float)
    created_at = Column(DateTime)
