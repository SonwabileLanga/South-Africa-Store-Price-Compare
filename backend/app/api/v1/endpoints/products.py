"""
Product API endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.product import Product as ProductModel
from app.schemas.product import Product, ProductCreate, ProductUpdate, ProductWithPrices
from app.services.product_service import ProductService

router = APIRouter()


@router.get("/", response_model=List[Product])
async def get_products(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    search: Optional[str] = None,
    retailer_id: Optional[int] = None,
    category_id: Optional[int] = None,
    brand: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get products with optional filtering"""
    service = ProductService(db)
    products = service.get_products(
        skip=skip,
        limit=limit,
        search=search,
        retailer_id=retailer_id,
        category_id=category_id,
        brand=brand
    )
    return products


@router.get("/{product_id}", response_model=ProductWithPrices)
async def get_product(
    product_id: int,
    include_prices: bool = Query(True),
    days: int = Query(30, ge=1, le=365),
    db: Session = Depends(get_db)
):
    """Get a specific product with price history"""
    service = ProductService(db)
    product = service.get_product_with_prices(product_id, include_prices, days)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.post("/", response_model=Product)
async def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    """Create a new product"""
    service = ProductService(db)
    return service.create_product(product)


@router.put("/{product_id}", response_model=Product)
async def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):
    """Update a product"""
    service = ProductService(db)
    updated_product = service.update_product(product_id, product)
    if not updated_product:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated_product


@router.delete("/{product_id}")
async def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    """Delete a product"""
    service = ProductService(db)
    success = service.delete_product(product_id)
    if not success:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": "Product deleted successfully"}


@router.get("/search/suggestions")
async def get_search_suggestions(
    q: str = Query(..., min_length=2),
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    """Get search suggestions for products"""
    service = ProductService(db)
    suggestions = service.get_search_suggestions(q, limit)
    return {"suggestions": suggestions}

