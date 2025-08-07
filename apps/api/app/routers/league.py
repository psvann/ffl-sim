from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..db import get_db, Base, engine
from ..models import League, Team, Game
from ..schemas import LeagueCreate, LeagueSummary, TeamSummary, GameSummary
from ..services.sim import seed_league, simulate_week

router = APIRouter()

@router.post("/league", response_model=LeagueSummary)
def create_league(payload: LeagueCreate, db: Session = Depends(get_db)):
    # create tables (dev mode) - replace with Alembic later
    Base.metadata.create_all(bind=engine)

    league = League(name=payload.name)
    db.add(league)
    db.commit()
    db.refresh(league)

    seed_league(db, league)
    db.commit()

    return get_league(league.id, db)

@router.get("/league/{league_id}", response_model=LeagueSummary)
def get_league(league_id: int, db: Session = Depends(get_db)):
    league = db.query(League).filter(League.id == league_id).first()
    if not league:
        raise HTTPException(status_code=404, detail="League not found")

    teams = db.query(Team).filter(Team.league_id == league_id).all()
    standings = sorted(teams, key=lambda t: (t.wins, -t.losses), reverse=True)
    standings_out = [
        TeamSummary(id=t.id, name=t.name, wins=t.wins, losses=t.losses, ties=t.ties) for t in standings
    ]

    recent_games_q = (
        db.query(Game)
        .filter(Game.league_id == league_id, Game.week == max(1, league.current_week - 1))
        .all()
    )
    recent_games = [
        GameSummary(id=g.id, week=g.week, home_id=g.home_id, away_id=g.away_id,
                    home_pts=g.home_pts, away_pts=g.away_pts, played=g.played)
        for g in recent_games_q
    ]

    return LeagueSummary(
        id=league.id,
        name=league.name,
        current_week=league.current_week,
        num_weeks=league.num_weeks,
        standings=standings_out,
        recent_games=recent_games,
    )

@router.post("/league/{league_id}/advance", response_model=LeagueSummary)
def advance_week(league_id: int, db: Session = Depends(get_db)):
    league = db.query(League).filter(League.id == league_id).first()
    if not league:
        raise HTTPException(status_code=404, detail="League not found")
    if league.current_week > league.num_weeks:
        raise HTTPException(status_code=400, detail="Season complete")

    simulate_week(db, league)
    db.commit()
    return get_league(league_id, db)

@router.get("/leagues", response_model=list[LeagueSummary])
def list_leagues(db: Session = Depends(get_db)):
    leagues = db.query(League).all()
    return [get_league(l.id, db) for l in leagues]
