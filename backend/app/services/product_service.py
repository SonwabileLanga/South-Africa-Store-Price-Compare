"""
Product service for business logic
"""

from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, desc, func
from typing import List, Optional
from datetime import datetime, timedelta
from app.models.product import Product as ProductModel
from app.models.price import Price as PriceModel
from app.schemas.product import ProductCreate, ProductUpdate, ProductWithPrices
from app.schemas.price import Price


class ProductService:
    """Service for product-related operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_products(
        self,
        skip: int = 0,
        limit: int = 100,
        search: Optional[str] = None,
        retailer_id: Optional[int] = None,
        category_id: Optional[int] = None,
        brand: Optional[str] = None
    ) -> List[ProductModel]:
        """Get products with filtering"""
        query = self.db.query(ProductModel).filter(ProductModel.is_active == True)
        
        if search:
            search_term = f"%{search}%"
            query = query.filter(
                or_(
                    ProductModel.name.ilike(search_term),
                    ProductModel.brand.ilike(search_term),
                    ProductModel.description.ilike(search_term)
                )
            )
        
        if retailer_id:
            query = query.filter(ProductModel.retailer_id == retailer_id)
        
        if category_id:
            query = query.filter(ProductModel.category_id == category_id)
        
        if brand:
            query = query.filter(ProductModel.brand.ilike(f"%{brand}%"))
        
        return query.offset(skip).limit(limit).all()
    
    def get_product_with_prices(
        self,
        product_id: int,
        include_prices: bool = True,
        days: int = 30
    ) -> Optional[ProductWithPrices]:
        """Get product with price history"""
        product = self.db.query(ProductModel).filter(
            ProductModel.id == product_id,
            ProductModel.is_active == True
        ).first()
        
        if not product:
            return None
        
        result = ProductWithPrices(
            id=product.id,
            name=product.name,
            description=product.description,
            brand=product.brand,
            barcode=product.barcode,
            sku=product.sku,
            image_url=product.image_url,
            unit=product.unit,
            size=product.size,
            retailer_id=product.retailer_id,
            category_id=product.category_id,
            is_active=product.is_active,
            created_at=product.created_at,
            updated_at=product.updated_at,
            retailer=product.retailer,
            category=product.category,
            prices=[],
            current_price=None,
            price_trend=None
        )
        
        if include_prices:
            # Get price history
            start_date = datetime.utcnow() - timedelta(days=days)
            prices = self.db.query(PriceModel).filter(
                and_(
                    PriceModel.product_id == product_id,
                    PriceModel.scraped_at >= start_date
                )
            ).order_by(PriceModel.scraped_at.desc()).all()
            
            result.prices = prices
            result.current_price = prices[0] if prices else None
            
            # Calculate price trend
            if len(prices) >= 2:
                recent_price = prices[0].price
                older_price = prices[-1].price
                if recent_price > older_price:
                    result.price_trend = "up"
                elif recent_price < older_price:
                    result.price_trend = "down"
                else:
                    result.price_trend = "stable"
        
        return result
    
    def create_product(self, product_data: ProductCreate) -> ProductModel:
        """Create a new product"""
        product = ProductModel(**product_data.dict())
        self.db.add(product)
        self.db.commit()
        self.db.refresh(product)
        return product
    
    def update_product(self, product_id: int, product_data: ProductUpdate) -> Optional[ProductModel]:
        """Update a product"""
        product = self.db.query(ProductModel).filter(ProductModel.id == product_id).first()
        if not product:
            return None
        
        update_data = product_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(product, field, value)
        
        self.db.commit()
        self.db.refresh(product)
        return product
    
    def delete_product(self, product_id: int) -> bool:
        """Delete a product (soft delete)"""
        product = self.db.query(ProductModel).filter(ProductModel.id == product_id).first()
        if not product:
            return False
        
        product.is_active = False
        self.db.commit()
        return True
    
    def get_search_suggestions(self, query: str, limit: int = 10) -> List[str]:
        """Get search suggestions for products"""
        search_term = f"%{query}%"
        suggestions = self.db.query(ProductModel.name).filter(
            and_(
                ProductModel.is_active == True,
                ProductModel.name.ilike(search_term)
            )
        ).distinct().limit(limit).all()
        
        return [suggestion[0] for suggestion in suggestions]




