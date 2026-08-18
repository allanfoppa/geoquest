from geoalchemy2.functions import ST_Distance, ST_MakePoint, ST_SetSRID, ST_X, ST_Y
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.features.treasures.models import Treasure
from app.features.treasures.schemas import TreasureCreate, TreasureOut, HuntResult


def _point(longitude: float, latitude: float):
    """Build a SRID-4326 geography point from lon/lat (note: PostGIS wants lon first)."""
    return ST_SetSRID(ST_MakePoint(longitude, latitude), 4326)


def _to_out(treasure: Treasure, longitude: float, latitude: float) -> TreasureOut:
    return TreasureOut(
        id=treasure.id,
        name=treasure.name,
        biome=treasure.biome,
        found=treasure.found,
        longitude=longitude,
        latitude=latitude,
    )


def create_treasure(db: Session, payload: TreasureCreate) -> TreasureOut:
    treasure = Treasure(
        name=payload.name,
        biome=payload.biome,
        location=_point(payload.longitude, payload.latitude),
    )
    db.add(treasure)
    db.commit()
    db.refresh(treasure)
    return _to_out(treasure, payload.longitude, payload.latitude)


def list_treasures(db: Session) -> list[TreasureOut]:
    rows = db.execute(
        select(
            Treasure,
            ST_X(Treasure.location.cast(Treasure.location.type)).label("lon"),
            ST_Y(Treasure.location.cast(Treasure.location.type)).label("lat"),
        )
    ).all()
    return [_to_out(t, lon, lat) for t, lon, lat in rows]


def _temperature_for(distance_meters: float) -> str:
    if distance_meters < 5:
        return "found!"
    if distance_meters < 100:
        return "hot"
    if distance_meters < 500:
        return "warm"
    if distance_meters < 2000:
        return "cold"
    return "freezing"


def hunt_nearest(db: Session, latitude: float, longitude: float) -> HuntResult | None:
    """Find the closest un-found treasure and how far the player is from it.

    This is the whole point of using PostGIS instead of plain lat/lon columns:
    ST_Distance on a geography column returns meters on the sphere, not the
    (wrong) Euclidean distance you'd get from raw degrees.
    """
    origin = _point(longitude, latitude)
    distance_col = ST_Distance(Treasure.location, origin).label("distance_meters")

    row = db.execute(
        select(Treasure, distance_col)
        .where(Treasure.found.is_(False))
        .order_by(distance_col.asc())
        .limit(1)
    ).first()

    if row is None:
        return None

    treasure, distance_meters = row
    return HuntResult(
        treasure_id=treasure.id,
        name=treasure.name,
        distance_meters=round(distance_meters, 1),
        temperature=_temperature_for(distance_meters),
    )