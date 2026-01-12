from __future__ import annotations

from fastapi import APIRouter, Depends, Query
from sqlalchemy import asc, desc, or_
from sqlalchemy.orm import Session, joinedload

from app.db import get_db
from app.models.catalog import Product, ProductVariant
from app.schemas.products import ProductDetailOut, ProductOut

router = APIRouter()


@router.get("", response_model=list[ProductOut])
def list_products(
    db: Session = Depends(get_db),
    q: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    size: str | None = None,
    color: str | None = None,
    in_stock: bool | None = None,
    sort: str = Query(default="newest", pattern="^(newest|price_asc|price_desc)$"),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    query = db.query(Product).filter(Product.active.is_(True))

    if q:
        q_like = f"%{q.strip()}%"
        query = query.filter(or_(Product.name.ilike(q_like), Product.description.ilike(q_like)))

    if min_price is not None:
        query = query.filter(Product.price >= min_price)
    if max_price is not None:
        query = query.filter(Product.price <= max_price)

    if any([size, color, in_stock is not None]):
        query = query.join(ProductVariant, ProductVariant.product_id == Product.id)
        if size:
            query = query.filter(ProductVariant.size == size)
        if color:
            query = query.filter(ProductVariant.color == color)
        if in_stock is True:
            query = query.filter(ProductVariant.stock_qty > 0)

    if sort == "price_asc":
        query = query.order_by(asc(Product.price))
    elif sort == "price_desc":
        query = query.order_by(desc(Product.price))
    else:
        query = query.order_by(desc(Product.created_at))

    query = query.offset(offset).limit(limit)
    return query.all()


@router.get("/{product_id}", response_model=ProductDetailOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = (
        db.query(Product)
        .filter(Product.id == product_id, Product.active.is_(True))
        .options(joinedload(Product.variants), joinedload(Product.images))
        .first()
    )
    return product
