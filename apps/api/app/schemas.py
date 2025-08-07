from pydantic import BaseModel
from typing import List, Optional

class TeamSummary(BaseModel):
    id: int
    name: str
    wins: int
    losses: int
    ties: int

class GameSummary(BaseModel):
    id: int
    week: int
    home_id: int
    away_id: int
    home_pts: int
    away_pts: int
    played: bool

class LeagueCreate(BaseModel):
    name: str = "Sandbox League"

class LeagueSummary(BaseModel):
    id: int
    name: str
    current_week: int
    num_weeks: int
    standings: List[TeamSummary]
    recent_games: List[GameSummary]

    class Config:
        from_attributes = True
