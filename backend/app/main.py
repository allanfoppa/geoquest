from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.database import Base, engine
from app.routers import legend, treasures

app = FastAPI(title="GeoQuest API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten this before anything resembling production
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(treasures.router)
app.include_router(legend.router)


@app.on_event("startup")
def on_startup() -> None:
    # Make sure PostGIS is enabled, then create tables. 
    # In a real project this would be replaced by Alembic migrations.
    with engine.connect() as conn:
        conn.execute(text("CREATE EXTENSION IF NOT EXISTS postgis"))
        conn.commit()
    Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"status": "ok"}
