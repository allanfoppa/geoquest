"""Quick and dirty seeding script — hit the running API to plant a few treasures.

Usage:
    python seed.py
"""

import httpx

API_URL = "http://localhost:8000"

TREASURES = [
    {"name": "Chest of the Lost Gaucho", "biome": "pampa", "latitude": -30.005, "longitude": -51.20},
    {"name": "Amulet of the Rio Grande", "biome": "riverbank", "latitude": -29.99, "longitude": -51.18},
    {"name": "Crown of the Serra", "biome": "hills", "latitude": -30.03, "longitude": -51.25},
]

for treasure in TREASURES:
    response = httpx.post(f"{API_URL}/treasures/", json=treasure)
    response.raise_for_status()
    print("Seeded:", response.json())
