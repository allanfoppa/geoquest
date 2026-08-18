from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.schemas import HuntRequest, HuntResult, TreasureCreate, TreasureOut

router = APIRouter(prefix="/treasures", tags=["treasures"])


@router.get("/", response_model=list[TreasureOut])
def get_treasures(db: Session = Depends(get_db)):
    return crud.list_treasures(db)


@router.post("/", response_model=TreasureOut, status_code=201)
def post_treasure(payload: TreasureCreate, db: Session = Depends(get_db)):
    return crud.create_treasure(db, payload)


@router.post("/hunt", response_model=HuntResult)
def hunt(payload: HuntRequest, db: Session = Depends(get_db)):
    result = crud.hunt_nearest(db, payload.latitude, payload.longitude)
    if result is None:
        raise HTTPException(status_code=404, detail="No treasures left to find")
    return result
