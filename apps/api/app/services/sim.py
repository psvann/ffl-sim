import random
from typing import List, Tuple
from sqlalchemy.orm import Session
from .models import League, Team, Game

TEAM_NAMES = [
    "Anchorage Orcas","Boston Harbor","Crescent City Kings","Denver Peaks","Emerald City",
    "Fargo Wildcats","Gotham Guards","Heartland Hawks","Iron Range","Jackson Jacks",
    "Kingsport Knights","Lone Star Longhorns","Motor City Mach","Nashville Notes","Ocean City",
    "Pioneer Pioneers","Queen City","River City Rush","Steel City","Twin Ports",
    "Uptown Union","Valley Vipers","Windy City","Yellowstone","Zephyr Bay",
    "Albany Atlas","Boulder Bears","Coyote Bluff","Duluth Drifters","Essex Eagles",
    "Flagstaff Fire","Garden State","Highland Harriers"
]

def seed_league(db: Session, league: League):
    # Create 32 teams with random-ish ratings
    random.seed(league.sim_seed)
    for i in range(32):
        off = random.randint(45, 85)
        deff = random.randint(45, 85)
        t = Team(league_id=league.id, name=TEAM_NAMES[i], market="", off_rating=off, def_rating=deff)
        db.add(t)
    db.flush()

    # Simple schedule: for each week, shuffle teams and pair them
    teams = db.query(Team).filter(Team.league_id == league.id).all()
    team_ids = [t.id for t in teams]
    weeks = league.num_weeks
    for w in range(1, weeks + 1):
        random.shuffle(team_ids)
        pairs = [(team_ids[i], team_ids[i+1]) for i in range(0, len(team_ids), 2)]
        for home, away in pairs:
            g = Game(league_id=league.id, week=w, home_id=home, away_id=away)
            db.add(g)

def simulate_week(db: Session, league: League):
    rnd = random.Random(league.sim_seed + league.current_week * 1000)
    games = db.query(Game).filter(Game.league_id == league.id, Game.week == league.current_week).all()
    id_to_team = {t.id: t for t in db.query(Team).filter(Team.league_id == league.id).all()}

    for g in games:
        if g.played:
            continue
        home = id_to_team[g.home_id]
        away = id_to_team[g.away_id]

        # basic rating delta
        mu_home = 20 + (home.off_rating - away.def_rating) * 0.15 + 1.5  # small HFA
        mu_away = 20 + (away.off_rating - home.def_rating) * 0.15
        home_pts = max(3, int(rnd.gauss(mu_home, 7)))
        away_pts = max(0, int(rnd.gauss(mu_away, 7)))

        # no ties (OT bump)
        if home_pts == away_pts:
            home_pts += rnd.randint(3, 6)

        g.home_pts = home_pts
        g.away_pts = away_pts
        g.played = True
        # update standings
        if home_pts > away_pts:
            home.wins += 1
            away.losses += 1
        elif away_pts > home_pts:
            away.wins += 1
            home.losses += 1
        else:
            home.ties += 1
            away.ties += 1

    # advance week
    league.current_week += 1
