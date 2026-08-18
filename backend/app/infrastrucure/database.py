import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# In production, load this from a proper settings/env layer (pydantic-settings).
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://geoquest:geoquest@localhost:5432/geoquest",
)

engine = create_engine(DATABASE_URL, echo=False, future=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """FastAPI dependency that yields a DB session and always closes it."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()