from sqlalchemy import Column, Integer, String, ForeignKey, JSON, Boolean
from sqlalchemy.orm import relationship
from .db import Base

class League(Base):
    __tablename__ = "leagues"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    num_weeks = Column(Integer, default=17)
    current_week = Column(Integer, default=1)
    sim_seed = Column(Integer, default=42)

    teams = relationship("Team", back_populates="league", cascade="all, delete-orphan")
    games = relationship("Game", back_populates="league", cascade="all, delete-orphan")

class Team(Base):
    __tablename__ = "teams"
    id = Column(Integer, primary_key=True, index=True)
    league_id = Column(Integer, ForeignKey("leagues.id"), index=True)
    name = Column(String, nullable=False)
    market = Column(String, default="")
    off_rating = Column(Integer, default=50)
    def_rating = Column(Integer, default=50)
    wins = Column(Integer, default=0)
    losses = Column(Integer, default=0)
    ties = Column(Integer, default=0)

    league = relationship("League", back_populates="teams")
    home_games = relationship("Game", back_populates="home_team", foreign_keys="Game.home_id")
    away_games = relationship("Game", back_populates="away_team", foreign_keys="Game.away_id")

class Game(Base):
    __tablename__ = "games"
    id = Column(Integer, primary_key=True, index=True)
    league_id = Column(Integer, ForeignKey("leagues.id"), index=True)
    week = Column(Integer, index=True)
    home_id = Column(Integer, ForeignKey("teams.id"), index=True)
    away_id = Column(Integer, ForeignKey("teams.id"), index=True)
    home_pts = Column(Integer, default=0)
    away_pts = Column(Integer, default=0)
    played = Column(Boolean, default=False)
    boxscore = Column(JSON, default={})

    league = relationship("League", back_populates="games")
    home_team = relationship("Team", foreign_keys=[home_id])
    away_team = relationship("Team", foreign_keys=[away_id])
