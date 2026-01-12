from datetime import datetime

from pydantic import BaseModel


class OrderItemOut(BaseModel):
    id: int
    qty: int
    unit_price: float
    product_name_snapshot: str
    variant_snapshot: str


class OrderOut(BaseModel):
    id: int
    status: str
    subtotal: float
    total: float
    created_at: datetime
    items: list[OrderItemOut]
