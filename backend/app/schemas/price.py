"""
Price schemas for API serialization
"""

from pydantic import BaseModel
from typing import Optional, List, TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from .product import Product
    from .retailer import Retailer


class PriceBase(BaseModel):
    """Base price schema"""
    price: float
    original_price: Optional[float] = None
    discount_percentage: Optional[float] = None
    is_on_sale: bool = False
    product_id: int
    retailer_id: int


class PriceCreate(PriceBase):
    """Schema for creating a price"""
    pass


class Price(PriceBase):
    """Schema for price response"""
    id: int
    scraped_at: datetime
    created_at: datetime
    product: Optional["Product"] = None
    retailer: Optional["Retailer"] = None
    
    class Config:
        from_attributes = True


class PriceWithProduct(Price):
    """Schema for price with product details"""
    product: "Product"
    retailer: "Retailer"


class PriceComparison(BaseModel):
    """Schema for price comparison across retailers"""
    product_name: str
    product_id: int
    category: Optional[str] = None
    brand: Optional[str] = None
    prices: List["Price"] = []
    cheapest_price: Optional["Price"] = None
    most_expensive_price: Optional["Price"] = None
    average_price: Optional[float] = None
    price_range: Optional[float] = None

