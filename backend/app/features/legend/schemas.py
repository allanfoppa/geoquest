from pydantic import BaseModel


class LegendRequest(BaseModel):
    treasure_name: str
    biome: str

class LegendResponse(BaseModel):
    legend: str