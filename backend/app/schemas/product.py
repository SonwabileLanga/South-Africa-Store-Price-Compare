"""
Product schemas for API serialization
"""

from pydantic import BaseModel, HttpUrl
from typing import Optional, List
from datetime import datetime
from .retailer import Retailer
from .category import Category
from .price import Price


class ProductBase(BaseModel):
    """Base product schema"""
    name: str
    description: Optional[str] = None
    brand: Optional[str] = None
    barcode: Optional[str] = None
    sku: Optional[str] = None
    image_url: Optional[HttpUrl] = None
    unit: Optional[str] = None
    size: Optional[str] = None
    retailer_id: int
    category_id: Optional[int] = None
    is_active: bool = True


class ProductCreate(ProductBase):
    """Schema for creating a product"""
    pass


class ProductUpdate(BaseModel):
    """Schema for updating a product"""
    name: Optional[str] = None
    description: Optional[str] = None
    brand: Optional[str] = None
    barcode: Optional[str] = None
    sku: Optional[str] = None
    image_url: Optional[HttpUrl] = None
    unit: Optional[str] = None
    size: Optional[str] = None
    category_id: Optional[int] = None
    is_active: Optional[bool] = None


class Product(ProductBase):
    """Schema for product response"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    retailer: Optional[Retailer] = None
    category: Optional[Category] = None
    
    class Config:
        from_attributes = True


class ProductWithPrices(Product):
    """Schema for product with price history"""
    prices: List[Price] = []
    current_price: Optional[Price] = None
    price_trend: Optional[str] = None  # "up", "down", "stable"

