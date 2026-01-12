from fastapi import FastAPI

from app.core.config import settings
from app.db import init_db
from app.routers import auth, cart, orders, products, seed, users


def create_app() -> FastAPI:
    app = FastAPI(title="Dress Shop API")

    @app.on_event("startup")
    def _startup() -> None:
        if settings.AUTO_CREATE_TABLES:
            init_db()

    app.include_router(auth.router, prefix="/auth", tags=["auth"])
    app.include_router(users.router, prefix="/users", tags=["users"])
    app.include_router(products.router, prefix="/products", tags=["products"])
    app.include_router(cart.router, prefix="/cart", tags=["cart"])
    app.include_router(orders.router, prefix="/orders", tags=["orders"])
    app.include_router(seed.router, tags=["seed"])

    return app


app = create_app()
