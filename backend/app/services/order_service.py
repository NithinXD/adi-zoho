from __future__ import annotations

from sqlalchemy.orm import Session, joinedload

from app.models.commerce import CartItem, Order, OrderItem


def checkout(db: Session, *, user_id: int) -> Order:
    from app.models.catalog import ProductVariant

    items = (
        db.query(CartItem)
        .join(CartItem.cart)
        .filter(CartItem.cart.has(user_id=user_id))
        .options(joinedload(CartItem.variant).joinedload(ProductVariant.product))
        .all()
    )
    if not items:
        raise ValueError("cart_empty")

    subtotal = 0
    order = Order(user_id=user_id, status="placed", subtotal=0, total=0)
    db.add(order)
    db.flush()  # get order.id

    for ci in items:
        variant = ci.variant
        product = variant.product

        if ci.qty <= 0:
            continue
        if variant.stock_qty < ci.qty:
            raise ValueError("insufficient_stock")

        variant.stock_qty -= ci.qty
        line_total = float(ci.unit_price) * ci.qty
        subtotal += line_total

        snapshot = f"size={variant.size or ''}, color={variant.color or ''}, sku={variant.sku}"
        oi = OrderItem(
            order_id=order.id,
            variant_id=variant.id,
            qty=ci.qty,
            unit_price=ci.unit_price,
            product_name_snapshot=product.name,
            variant_snapshot=snapshot,
        )
        db.add(oi)

    order.subtotal = subtotal
    order.total = subtotal

    # clear cart
    for ci in items:
        db.delete(ci)

    db.commit()
    db.refresh(order)
    return order
