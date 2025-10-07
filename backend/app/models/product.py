"""
Product model for storing product information
"""

from sqlalchemy import Column, Integer, String, Text, Float, Boolean, DateTime, ForeignKey, Index
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Product(Base):
    """Product model"""
    
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(500), nullable=False, index=True)
    description = Column(Text, nullable=True)
    brand = Column(String(200), nullable=True, index=True)
    barcode = Column(String(50), nullable=True, index=True)
    sku = Column(String(100), nullable=True, index=True)
    image_url = Column(String(500), nullable=True)
    unit = Column(String(50), nullable=True)  # kg, g, ml, l, etc.
    size = Column(String(100), nullable=True)  # 500g, 1kg, etc.
    
    # Foreign keys
    retailer_id = Column(Integer, ForeignKey("retailers.id"), nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=True)
    
    # Metadata
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    retailer = relationship("Retailer", back_populates="products")
    category = relationship("Category", back_populates="products")
    prices = relationship("Price", back_populates="product")
    
    # Indexes for better query performance
    __table_args__ = (
        Index('idx_product_retailer_name', 'retailer_id', 'name'),
        Index('idx_product_brand_name', 'brand', 'name'),
    )
    
    def __repr__(self):
        return f"<Product(name='{self.name}', retailer_id={self.retailer_id})>"

