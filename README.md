# GeoQuest

A playful geospatial treasure hunt built as a learning POC — each piece maps to a requirement from a real Full Stack + Geo job posting.

## What it does

1. Treasures are stored in PostgreSQL with a **PostGIS** `geography(Point)` column.
2. You click anywhere on a **Leaflet** map (React + TypeScript frontend).
3. The **FastAPI** backend runs a real spatial query (`ST_Distance`) to find the closest un-found treasure and tells you how "hot" or "cold" you are.
4. Optionally, an `/legend` endpoint calls an LLM to generate flavor text fora treasure — the AI/ML integration bullet from the posting.

## Running it

```bash
# Run for the first time to create the image with the dependencies (run again if needed update the dependencies)
docker compose up --build

# Run cleaning up the cache
docker compose build --no-cache

# Run to code
docker compose up -d

# to see the logs
docker compose logs -f backend

# once the backend is healthy:
python backend/seed.py
```

Then open http://localhost:5173 and click around the map.