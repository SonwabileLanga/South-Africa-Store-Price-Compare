"""
Retailer model for storing retailer information
"""

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Retailer(Base):
    """Retailer model"""
    
    __tablename__ = "retailers"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, index=True, nullable=False)
    display_name = Column(String(100), nullable=False)
    website_url = Column(String(500), nullable=False)
    logo_url = Column(String(500), nullable=True)
    is_active = Column(Boolean, default=True)
    scraping_config = Column(Text, nullable=True)  # JSON config for scraping
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    products = relationship("Product", back_populates="retailer")
    prices = relationship("Price", back_populates="retailer")
    
    def __repr__(self):
        return f"<Retailer(name='{self.name}')>"

