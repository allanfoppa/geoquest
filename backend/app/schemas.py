from pydantic import BaseModel, Field


class TreasureCreate(BaseModel):
    name: str
    biome: str = "forest"
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    language: str = "en"  # Optional, defaults to English


class TreasureOut(BaseModel):
    id: int
    name: str
    biome: str
    found: bool
    latitude: float
    longitude: float

    class Config:
        from_attributes = True


class HuntRequest(BaseModel):
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)


class HuntResult(BaseModel):
    treasure_id: int
    name: str
    distance_meters: float
    temperature: str  # "freezing" | "cold" | "warm" | "hot" | "found!"
