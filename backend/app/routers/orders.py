from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.db import get_db
from app.models.commerce import Order
from app.routers.deps import get_current_user
from app.schemas.orders import OrderOut
from app.services.order_service import checkout

router = APIRouter()


@router.post("/checkout", response_model=OrderOut)
def checkout_cart(db: Session = Depends(get_db), user=Depends(get_current_user)):
    try:
        order = checkout(db, user_id=user.id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    order = (
        db.query(Order)
        .filter(Order.id == order.id)
        .options(joinedload(Order.items))
        .first()
    )
    return order


@router.get("", response_model=list[OrderOut])
def list_orders(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return (
        db.query(Order)
        .filter(Order.user_id == user.id)
        .options(joinedload(Order.items))
        .order_by(Order.created_at.desc())
        .all()
    )
