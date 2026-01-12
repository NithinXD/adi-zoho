from __future__ import annotations

from sqlalchemy.orm import Session, joinedload

from app.models.catalog import Product, ProductVariant
from app.models.commerce import Cart, CartItem


def get_or_create_cart(db: Session, user_id: int) -> Cart:
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if cart:
        return cart
    cart = Cart(user_id=user_id)
    db.add(cart)
    db.commit()
    db.refresh(cart)
    return cart


def add_item(db: Session, *, user_id: int, variant_id: int, qty: int) -> Cart:
    if qty <= 0:
        raise ValueError("qty_must_be_positive")

    variant = (
        db.query(ProductVariant)
        .filter(ProductVariant.id == variant_id)
        .options(joinedload(ProductVariant.product))
        .first()
    )
    if not variant:
        raise ValueError("variant_not_found")

    cart = get_or_create_cart(db, user_id)

    existing = db.query(CartItem).filter(CartItem.cart_id == cart.id, CartItem.variant_id == variant_id).first()
    if existing:
        existing.qty += qty
        db.add(existing)
    else:
        item = CartItem(cart_id=cart.id, variant_id=variant_id, qty=qty, unit_price=variant.product.price)
        db.add(item)

    db.commit()
    db.refresh(cart)
    return cart


def update_item_qty(db: Session, *, user_id: int, item_id: int, qty: int) -> Cart:
    cart = get_or_create_cart(db, user_id)
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.cart_id == cart.id).first()
    if not item:
        raise ValueError("item_not_found")

    if qty <= 0:
        db.delete(item)
    else:
        item.qty = qty
        db.add(item)

    db.commit()
    db.refresh(cart)
    return cart


def remove_item(db: Session, *, user_id: int, item_id: int) -> Cart:
    cart = get_or_create_cart(db, user_id)
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.cart_id == cart.id).first()
    if not item:
        raise ValueError("item_not_found")

    db.delete(item)
    db.commit()
    db.refresh(cart)
    return cart
