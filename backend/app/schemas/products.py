from datetime import datetime

from pydantic import BaseModel


class ProductImageOut(BaseModel):
    id: int
    url: str
    sort_order: int


class ProductVariantOut(BaseModel):
    id: int
    sku: str
    size: str | None
    color: str | None
    stock_qty: int


class ProductOut(BaseModel):
    id: int
    sku: str
    name: str
    description: str | None
    price: float
    currency: str
    active: bool
    created_at: datetime


class ProductDetailOut(ProductOut):
    variants: list[ProductVariantOut]
    images: list[ProductImageOut]
