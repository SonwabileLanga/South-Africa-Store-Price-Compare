"""
Retailer schemas for API serialization
"""

from pydantic import BaseModel, HttpUrl
from typing import Optional
from datetime import datetime


class RetailerBase(BaseModel):
    """Base retailer schema"""
    name: str
    display_name: str
    website_url: HttpUrl
    logo_url: Optional[HttpUrl] = None
    is_active: bool = True
    scraping_config: Optional[str] = None


class RetailerCreate(RetailerBase):
    """Schema for creating a retailer"""
    pass


class RetailerUpdate(BaseModel):
    """Schema for updating a retailer"""
    display_name: Optional[str] = None
    website_url: Optional[HttpUrl] = None
    logo_url: Optional[HttpUrl] = None
    is_active: Optional[bool] = None
    scraping_config: Optional[str] = None


class Retailer(RetailerBase):
    """Schema for retailer response"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True

