from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_db
from app.routers.deps import get_current_user
from app.schemas.users import UserPublic, UserUpdate

router = APIRouter()


@router.get("/me", response_model=UserPublic)
def me(user=Depends(get_current_user)):
    return user


@router.patch("/me", response_model=UserPublic)
def update_me(payload: UserUpdate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if payload.full_name is not None:
        user.full_name = payload.full_name
    if payload.phone is not None:
        user.phone = payload.phone

    db.add(user)
    db.commit()
    db.refresh(user)
    return user
