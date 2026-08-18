from geoalchemy2 import Geography
from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import Mapped

from app.infrastrucure.database import Base


class Treasure(Base):
    """A treasure buried somewhere on the map.

    `location` uses PostGIS' geography(Point) type so distance queries
    (ST_Distance, ST_DWithin) return real-world meters instead of
    raw degrees, which is the classic geo-newbie trap.
    """

    __tablename__ = "treasures"

    id: Mapped[int] = Column(Integer, primary_key=True, index=True)
    name: Mapped[str] = Column(String, nullable=False)
    biome: Mapped[str] = Column(String, nullable=False, default="forest")
    found: Mapped[bool] = Column(Boolean, default=False, nullable=False)
    location = Column(Geography(geometry_type="POINT", srid=4326), nullable=False)