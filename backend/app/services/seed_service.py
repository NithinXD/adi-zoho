from __future__ import annotations

from sqlalchemy.orm import Session

from app.models.catalog import Product, ProductImage, ProductVariant


def seed_if_empty(db: Session) -> None:
    exists = db.query(Product).first()
    if exists:
        return

    p1 = Product(
        sku="DRESS-001",
        name="Classic Red Dress",
        description="A classic red dress for evenings.",
        price=79.99,
        currency="USD",
        active=True,
    )
    p1.variants = [
        ProductVariant(product=p1, sku="DRESS-001-RED-S", size="S", color="Red", stock_qty=10),
        ProductVariant(product=p1, sku="DRESS-001-RED-M", size="M", color="Red", stock_qty=8),
    ]
    p1.images = [ProductImage(product=p1, url="https://via.placeholder.com/600x800?text=Red+Dress", sort_order=0)]

    p2 = Product(
        sku="DRESS-002",
        name="Summer Floral Dress",
        description="Lightweight floral dress for summer.",
        price=59.50,
        currency="USD",
        active=True,
    )
    p2.variants = [
        ProductVariant(product=p2, sku="DRESS-002-FLR-S", size="S", color="Floral", stock_qty=12),
        ProductVariant(product=p2, sku="DRESS-002-FLR-M", size="M", color="Floral", stock_qty=5),
        ProductVariant(product=p2, sku="DRESS-002-FLR-L", size="L", color="Floral", stock_qty=0),
    ]
    p2.images = [ProductImage(product=p2, url="https://via.placeholder.com/600x800?text=Floral+Dress", sort_order=0)]

    db.add_all([p1, p2])
    db.commit()
