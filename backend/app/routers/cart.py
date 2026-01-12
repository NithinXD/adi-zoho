from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload

from app.db import get_db
from app.models.catalog import ProductVariant
from app.models.commerce import Cart, CartItem
from app.routers.deps import get_current_user
from app.schemas.cart import AddCartItemRequest, CartItemOut, CartOut, UpdateCartItemRequest
from app.services.cart_service import add_item, get_or_create_cart, remove_item, update_item_qty

router = APIRouter()


def _cart_to_out(cart: Cart) -> CartOut:
    items_out: list[CartItemOut] = []
    subtotal = 0.0
    for it in cart.items:
        variant = it.variant
        product = variant.product
        line = float(it.unit_price) * it.qty
        subtotal += line
        items_out.append(
            CartItemOut(
                id=it.id,
                variant_id=it.variant_id,
                qty=it.qty,
                unit_price=float(it.unit_price),
                variant_sku=variant.sku,
                product_name=product.name,
                size=variant.size,
                color=variant.color,
            )
        )
    return CartOut(id=cart.id, items=items_out, subtotal=subtotal)


@router.get("", response_model=CartOut)
def get_my_cart(db: Session = Depends(get_db), user=Depends(get_current_user)):
    cart = (
        db.query(Cart)
        .filter(Cart.user_id == user.id)
        .options(joinedload(Cart.items).joinedload(CartItem.variant).joinedload(ProductVariant.product))
        .first()
    )
    if not cart:
        cart = get_or_create_cart(db, user.id)
        cart = (
            db.query(Cart)
            .filter(Cart.id == cart.id)
            .options(joinedload(Cart.items).joinedload(CartItem.variant).joinedload(ProductVariant.product))
            .first()
        )
    return _cart_to_out(cart)


@router.post("/items", response_model=CartOut)
def add_to_cart(payload: AddCartItemRequest, db: Session = Depends(get_db), user=Depends(get_current_user)):
    try:
        add_item(db, user_id=user.id, variant_id=payload.variant_id, qty=payload.qty)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    cart = (
        db.query(Cart)
        .filter(Cart.user_id == user.id)
        .options(joinedload(Cart.items).joinedload(CartItem.variant).joinedload(ProductVariant.product))
        .first()
    )
    return _cart_to_out(cart)


@router.patch("/items/{item_id}", response_model=CartOut)
def update_cart_item(item_id: int, payload: UpdateCartItemRequest, db: Session = Depends(get_db), user=Depends(get_current_user)):
    try:
        update_item_qty(db, user_id=user.id, item_id=item_id, qty=payload.qty)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    cart = (
        db.query(Cart)
        .filter(Cart.user_id == user.id)
        .options(joinedload(Cart.items).joinedload(CartItem.variant).joinedload(ProductVariant.product))
        .first()
    )
    return _cart_to_out(cart)


@router.delete("/items/{item_id}", response_model=CartOut)
def delete_cart_item(item_id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    try:
        remove_item(db, user_id=user.id, item_id=item_id)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    cart = (
        db.query(Cart)
        .filter(Cart.user_id == user.id)
        .options(joinedload(Cart.items).joinedload(CartItem.variant).joinedload(ProductVariant.product))
        .first()
    )
    return _cart_to_out(cart)
