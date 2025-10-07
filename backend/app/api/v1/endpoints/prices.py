"""
Price API endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timedelta
from app.database import get_db
from app.schemas.price import Price, PriceComparison, PriceCreate
from app.services.price_service import PriceService

router = APIRouter()


@router.get("/", response_model=List[Price])
async def get_prices(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    product_id: Optional[int] = None,
    retailer_id: Optional[int] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    db: Session = Depends(get_db)
):
    """Get prices with optional filtering"""
    service = PriceService(db)
    prices = service.get_prices(
        skip=skip,
        limit=limit,
        product_id=product_id,
        retailer_id=retailer_id,
        start_date=start_date,
        end_date=end_date
    )
    return prices


@router.get("/comparison", response_model=List[PriceComparison])
async def compare_prices(
    product_name: Optional[str] = None,
    category_id: Optional[int] = None,
    brand: Optional[str] = None,
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Compare prices across retailers for similar products"""
    service = PriceService(db)
    comparisons = service.compare_prices(
        product_name=product_name,
        category_id=category_id,
        brand=brand,
        limit=limit
    )
    return comparisons


@router.get("/trends/{product_id}")
async def get_price_trends(
    product_id: int,
    days: int = Query(30, ge=1, le=365),
    db: Session = Depends(get_db)
):
    """Get price trends for a specific product"""
    service = PriceService(db)
    trends = service.get_price_trends(product_id, days)
    if not trends:
        raise HTTPException(status_code=404, detail="Product not found or no price data")
    return trends


@router.get("/cheapest")
async def get_cheapest_products(
    category_id: Optional[int] = None,
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get cheapest products by category"""
    service = PriceService(db)
    products = service.get_cheapest_products(category_id, limit)
    return products


@router.get("/on-sale")
async def get_products_on_sale(
    min_discount: float = Query(10.0, ge=0.0, le=100.0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get products currently on sale"""
    service = PriceService(db)
    products = service.get_products_on_sale(min_discount, limit)
    return products


@router.post("/", response_model=Price)
async def create_price(
    price: PriceCreate,
    db: Session = Depends(get_db)
):
    """Create a new price record"""
    service = PriceService(db)
    return service.create_price(price)




