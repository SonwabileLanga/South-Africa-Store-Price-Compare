"""
Price service for business logic
"""

from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, desc, func
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from app.models.price import Price as PriceModel
from app.models.product import Product as ProductModel
from app.models.retailer import Retailer as RetailerModel
from app.schemas.price import Price, PriceComparison, PriceCreate


class PriceService:
    """Service for price-related operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_prices(
        self,
        skip: int = 0,
        limit: int = 100,
        product_id: Optional[int] = None,
        retailer_id: Optional[int] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> List[PriceModel]:
        """Get prices with filtering"""
        query = self.db.query(PriceModel)
        
        if product_id:
            query = query.filter(PriceModel.product_id == product_id)
        
        if retailer_id:
            query = query.filter(PriceModel.retailer_id == retailer_id)
        
        if start_date:
            query = query.filter(PriceModel.scraped_at >= start_date)
        
        if end_date:
            query = query.filter(PriceModel.scraped_at <= end_date)
        
        return query.order_by(desc(PriceModel.scraped_at)).offset(skip).limit(limit).all()
    
    def compare_prices(
        self,
        product_name: Optional[str] = None,
        category_id: Optional[int] = None,
        brand: Optional[str] = None,
        limit: int = 10
    ) -> List[PriceComparison]:
        """Compare prices across retailers for similar products"""
        # Get current prices for products
        query = self.db.query(PriceModel).join(ProductModel).filter(
            ProductModel.is_active == True
        )
        
        if product_name:
            query = query.filter(ProductModel.name.ilike(f"%{product_name}%"))
        
        if category_id:
            query = query.filter(ProductModel.category_id == category_id)
        
        if brand:
            query = query.filter(ProductModel.brand.ilike(f"%{brand}%"))
        
        # Get the latest price for each product
        subquery = self.db.query(
            PriceModel.product_id,
            func.max(PriceModel.scraped_at).label('latest_scraped')
        ).group_by(PriceModel.product_id).subquery()
        
        latest_prices = query.join(
            subquery,
            and_(
                PriceModel.product_id == subquery.c.product_id,
                PriceModel.scraped_at == subquery.c.latest_scraped
            )
        ).all()
        
        # Group by product name for comparison
        product_groups = {}
        for price in latest_prices:
            product_name = price.product.name
            if product_name not in product_groups:
                product_groups[product_name] = {
                    'product_id': price.product_id,
                    'product_name': product_name,
                    'category': price.product.category.name if price.product.category else None,
                    'brand': price.product.brand,
                    'prices': []
                }
            product_groups[product_name]['prices'].append(price)
        
        # Create price comparisons
        comparisons = []
        for product_name, data in list(product_groups.items())[:limit]:
            prices = data['prices']
            if len(prices) < 2:  # Need at least 2 retailers for comparison
                continue
            
            prices_sorted = sorted(prices, key=lambda x: x.price)
            cheapest = prices_sorted[0]
            most_expensive = prices_sorted[-1]
            average_price = sum(p.price for p in prices) / len(prices)
            price_range = most_expensive.price - cheapest.price
            
            comparison = PriceComparison(
                product_name=data['product_name'],
                product_id=data['product_id'],
                category=data['category'],
                brand=data['brand'],
                prices=prices,
                cheapest_price=cheapest,
                most_expensive_price=most_expensive,
                average_price=round(average_price, 2),
                price_range=round(price_range, 2)
            )
            comparisons.append(comparison)
        
        return comparisons
    
    def get_price_trends(self, product_id: int, days: int = 30) -> Dict[str, Any]:
        """Get price trends for a specific product"""
        start_date = datetime.utcnow() - timedelta(days=days)
        
        prices = self.db.query(PriceModel).filter(
            and_(
                PriceModel.product_id == product_id,
                PriceModel.scraped_at >= start_date
            )
        ).order_by(PriceModel.scraped_at.asc()).all()
        
        if not prices:
            return None
        
        # Calculate trends
        current_price = prices[-1].price
        oldest_price = prices[0].price
        price_change = current_price - oldest_price
        price_change_percent = (price_change / oldest_price) * 100 if oldest_price > 0 else 0
        
        # Find min/max prices
        min_price = min(p.price for p in prices)
        max_price = max(p.price for p in prices)
        
        # Calculate volatility (standard deviation)
        avg_price = sum(p.price for p in prices) / len(prices)
        variance = sum((p.price - avg_price) ** 2 for p in prices) / len(prices)
        volatility = variance ** 0.5
        
        return {
            "product_id": product_id,
            "current_price": current_price,
            "oldest_price": oldest_price,
            "price_change": round(price_change, 2),
            "price_change_percent": round(price_change_percent, 2),
            "min_price": min_price,
            "max_price": max_price,
            "average_price": round(avg_price, 2),
            "volatility": round(volatility, 2),
            "data_points": len(prices),
            "trend_direction": "up" if price_change > 0 else "down" if price_change < 0 else "stable"
        }
    
    def get_cheapest_products(self, category_id: Optional[int] = None, limit: int = 20) -> List[Dict[str, Any]]:
        """Get cheapest products by category"""
        # Get latest prices for all products
        subquery = self.db.query(
            PriceModel.product_id,
            func.max(PriceModel.scraped_at).label('latest_scraped')
        ).group_by(PriceModel.product_id).subquery()
        
        query = self.db.query(PriceModel).join(ProductModel).join(
            subquery,
            and_(
                PriceModel.product_id == subquery.c.product_id,
                PriceModel.scraped_at == subquery.c.latest_scraped
            )
        ).filter(ProductModel.is_active == True)
        
        if category_id:
            query = query.filter(ProductModel.category_id == category_id)
        
        cheapest_products = query.order_by(PriceModel.price.asc()).limit(limit).all()
        
        return [
            {
                "product_id": price.product_id,
                "product_name": price.product.name,
                "brand": price.product.brand,
                "price": price.price,
                "retailer": price.retailer.display_name,
                "category": price.product.category.name if price.product.category else None
            }
            for price in cheapest_products
        ]
    
    def get_products_on_sale(self, min_discount: float = 10.0, limit: int = 20) -> List[Dict[str, Any]]:
        """Get products currently on sale"""
        # Get latest prices for products on sale
        subquery = self.db.query(
            PriceModel.product_id,
            func.max(PriceModel.scraped_at).label('latest_scraped')
        ).group_by(PriceModel.product_id).subquery()
        
        on_sale_products = self.db.query(PriceModel).join(ProductModel).join(
            subquery,
            and_(
                PriceModel.product_id == subquery.c.product_id,
                PriceModel.scraped_at == subquery.c.latest_scraped
            )
        ).filter(
            and_(
                ProductModel.is_active == True,
                PriceModel.is_on_sale == True,
                PriceModel.discount_percentage >= min_discount
            )
        ).order_by(desc(PriceModel.discount_percentage)).limit(limit).all()
        
        return [
            {
                "product_id": price.product_id,
                "product_name": price.product.name,
                "brand": price.product.brand,
                "current_price": price.price,
                "original_price": price.original_price,
                "discount_percentage": price.discount_percentage,
                "retailer": price.retailer.display_name,
                "category": price.product.category.name if price.product.category else None
            }
            for price in on_sale_products
        ]
    
    def create_price(self, price_data: PriceCreate) -> PriceModel:
        """Create a new price record"""
        price = PriceModel(**price_data.dict())
        self.db.add(price)
        self.db.commit()
        self.db.refresh(price)
        return price




