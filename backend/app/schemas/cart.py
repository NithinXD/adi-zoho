from pydantic import BaseModel, Field


class AddCartItemRequest(BaseModel):
    variant_id: int
    qty: int = Field(gt=0)


class UpdateCartItemRequest(BaseModel):
    qty: int


class CartItemOut(BaseModel):
    id: int
    variant_id: int
    qty: int
    unit_price: float
    variant_sku: str
    product_name: str
    size: str | None
    color: str | None


class CartOut(BaseModel):
    id: int
    items: list[CartItemOut]
    subtotal: float
