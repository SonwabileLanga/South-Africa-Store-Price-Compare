"""
Category schemas for API serialization
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class CategoryBase(BaseModel):
    """Base category schema"""
    name: str
    description: Optional[str] = None
    parent_id: Optional[int] = None


class CategoryCreate(CategoryBase):
    """Schema for creating a category"""
    pass


class CategoryUpdate(BaseModel):
    """Schema for updating a category"""
    name: Optional[str] = None
    description: Optional[str] = None
    parent_id: Optional[int] = None


class Category(CategoryBase):
    """Schema for category response"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    parent: Optional['Category'] = None
    children: List['Category'] = []
    
    class Config:
        from_attributes = True


# Update forward references
Category.model_rebuild()

