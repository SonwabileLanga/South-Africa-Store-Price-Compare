"""
Price model for storing historical price data
"""

from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey, Index, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Price(Base):
    """Price model for historical price tracking"""
    
    __tablename__ = "prices"
    
    id = Column(Integer, primary_key=True, index=True)
    price = Column(Float, nullable=False)
    original_price = Column(Float, nullable=True)  # Before discount
    discount_percentage = Column(Float, nullable=True)
    is_on_sale = Column(Boolean, default=False)
    
    # Foreign keys
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    retailer_id = Column(Integer, ForeignKey("retailers.id"), nullable=False)
    
    # Timestamps
    scraped_at = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    product = relationship("Product", back_populates="prices")
    retailer = relationship("Retailer", back_populates="prices")
    
    # Indexes for better query performance
    __table_args__ = (
        Index('idx_price_product_scraped', 'product_id', 'scraped_at'),
        Index('idx_price_retailer_scraped', 'retailer_id', 'scraped_at'),
        Index('idx_price_scraped_at', 'scraped_at'),
    )
    
    def __repr__(self):
        return f"<Price(product_id={self.product_id}, price={self.price}, scraped_at={self.scraped_at})>"

