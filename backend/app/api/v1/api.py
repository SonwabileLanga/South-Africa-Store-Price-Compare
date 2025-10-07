"""
API v1 router configuration
"""

from fastapi import APIRouter
from app.api.v1.endpoints import products, prices, retailers, categories, scraping

api_router = APIRouter()

# Include all endpoint routers
api_router.include_router(products.router, prefix="/products", tags=["products"])
api_router.include_router(prices.router, prefix="/prices", tags=["prices"])
api_router.include_router(retailers.router, prefix="/retailers", tags=["retailers"])
api_router.include_router(categories.router, prefix="/categories", tags=["categories"])
api_router.include_router(scraping.router, prefix="/scraping", tags=["scraping"])

