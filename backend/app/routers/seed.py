from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.services.seed_service import seed_if_empty

router = APIRouter()


@router.post("/seed")
def seed(db: Session = Depends(get_db)):
    seed_if_empty(db)
    return {"status": "ok"}
