# ffl-sim (skeleton)

Text-first football franchise sim (GM/Owner) — Next.js + FastAPI + Postgres.

## Quick start

```bash
docker compose up --build
```

Then open:
- Web: http://localhost:3000
- API docs: http://localhost:8000/docs
- Adminer (DB): http://localhost:8080  (server: db, user: ffl, pass: ffl, db: ffl)
 
## What works in this skeleton
- Create a league with 32 fictional teams
- Auto-generate a 17-week schedule (simple pairing per week)
- Advance a week: simulates scores, updates standings
- League dashboard shows standings & recent results

## Next steps
- Add contracts/cap/draft modules
- Persist players/ratings progression
- Replace schedule with a more NFL-like generator
- Add tests and Alembic migrations (tables are created on startup for now)
```
