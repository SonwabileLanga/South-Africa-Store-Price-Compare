"""
Seed script to populate the database with initial data
"""

import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models import Retailer, Category, Product, Price
from app.database import Base
from datetime import datetime, timedelta
import random

def create_retailers():
    """Create initial retailers"""
    retailers = [
        {
            "name": "checkers",
            "display_name": "Checkers Sixty60",
            "website_url": "https://www.sixty60.co.za",
            "logo_url": "https://www.sixty60.co.za/logo.png",
            "is_active": True,
            "scraping_config": '{"base_url": "https://www.sixty60.co.za", "search_selector": ".product-item"}'
        },
        {
            "name": "pick_n_pay",
            "display_name": "Pick n Pay Online",
            "website_url": "https://www.pnp.co.za",
            "logo_url": "https://www.pnp.co.za/logo.png",
            "is_active": True,
            "scraping_config": '{"base_url": "https://www.pnp.co.za", "search_selector": ".product-card"}'
        },
        {
            "name": "woolworths",
            "display_name": "Woolworths Online",
            "website_url": "https://www.woolworths.co.za",
            "logo_url": "https://www.woolworths.co.za/logo.png",
            "is_active": True,
            "scraping_config": '{"base_url": "https://www.woolworths.co.za", "search_selector": ".product-tile"}'
        },
        {
            "name": "spar",
            "display_name": "Spar Online",
            "website_url": "https://www.spar.co.za",
            "logo_url": "https://www.spar.co.za/logo.png",
            "is_active": True,
            "scraping_config": '{"base_url": "https://www.spar.co.za", "search_selector": ".product-item"}'
        }
    ]
    
    return [Retailer(**retailer) for retailer in retailers]

def create_categories():
    """Create initial categories"""
    categories = [
        {"name": "Fruits & Vegetables", "description": "Fresh fruits and vegetables"},
        {"name": "Dairy & Eggs", "description": "Milk, cheese, yogurt, and eggs"},
        {"name": "Meat & Poultry", "description": "Fresh and frozen meat products"},
        {"name": "Bakery", "description": "Bread, pastries, and baked goods"},
        {"name": "Pantry", "description": "Canned goods, pasta, rice, and grains"},
        {"name": "Beverages", "description": "Soft drinks, juices, and water"},
        {"name": "Snacks", "description": "Chips, nuts, and other snacks"},
        {"name": "Frozen Foods", "description": "Frozen meals and ingredients"},
        {"name": "Health & Beauty", "description": "Personal care and health products"},
        {"name": "Household", "description": "Cleaning supplies and household items"}
    ]
    
    return [Category(**category) for category in categories]

def create_sample_products(retailers, categories):
    """Create sample products"""
    products = []
    
    sample_products = [
        {
            "name": "Fresh Milk 1L",
            "brand": "Clover",
            "unit": "L",
            "size": "1L",
            "category_name": "Dairy & Eggs"
        },
        {
            "name": "White Bread Loaf",
            "brand": "Albany",
            "unit": "loaf",
            "size": "700g",
            "category_name": "Bakery"
        },
        {
            "name": "Chicken Breast",
            "brand": "Spar",
            "unit": "kg",
            "size": "1kg",
            "category_name": "Meat & Poultry"
        },
        {
            "name": "Bananas",
            "brand": "Fresh",
            "unit": "kg",
            "size": "1kg",
            "category_name": "Fruits & Vegetables"
        },
        {
            "name": "Coca Cola 2L",
            "brand": "Coca Cola",
            "unit": "L",
            "size": "2L",
            "category_name": "Beverages"
        },
        {
            "name": "Rice 5kg",
            "brand": "Tastic",
            "unit": "kg",
            "size": "5kg",
            "category_name": "Pantry"
        },
        {
            "name": "Potato Chips",
            "brand": "Simba",
            "unit": "pack",
            "size": "150g",
            "category_name": "Snacks"
        },
        {
            "name": "Frozen Pizza",
            "brand": "McCain",
            "unit": "pack",
            "size": "400g",
            "category_name": "Frozen Foods"
        }
    ]
    
    for product_data in sample_products:
        category = next((c for c in categories if c.name == product_data["category_name"]), None)
        
        for retailer in retailers:
            product = Product(
                name=product_data["name"],
                brand=product_data["brand"],
                unit=product_data["unit"],
                size=product_data["size"],
                retailer_id=retailer.id,
                category_id=category.id if category else None,
                is_active=True
            )
            products.append(product)
    
    return products

def create_sample_prices(products, retailers):
    """Create sample price data"""
    prices = []
    
    for product in products:
        # Create prices for the last 30 days
        for days_ago in range(30):
            price_date = datetime.utcnow() - timedelta(days=days_ago)
            
            # Base price varies by retailer
            base_prices = {
                "checkers": 25.99,
                "pick_n_pay": 26.50,
                "woolworths": 28.99,
                "spar": 27.25
            }
            
            retailer_name = next((r.name for r in retailers if r.id == product.retailer_id), "unknown")
            base_price = base_prices.get(retailer_name, 25.00)
            
            # Add some random variation
            variation = random.uniform(-0.1, 0.1)  # ±10% variation
            current_price = base_price * (1 + variation)
            
            # Sometimes add a sale
            is_on_sale = random.random() < 0.1  # 10% chance of being on sale
            original_price = None
            discount_percentage = None
            
            if is_on_sale:
                original_price = current_price * random.uniform(1.1, 1.3)  # 10-30% markup
                discount_percentage = ((original_price - current_price) / original_price) * 100
            
            price = Price(
                price=round(current_price, 2),
                original_price=round(original_price, 2) if original_price else None,
                discount_percentage=round(discount_percentage, 2) if discount_percentage else None,
                is_on_sale=is_on_sale,
                product_id=product.id,
                retailer_id=product.retailer_id,
                scraped_at=price_date
            )
            prices.append(price)
    
    return prices

def seed_database():
    """Main seeding function"""
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        # Create retailers
        print("Creating retailers...")
        retailers = create_retailers()
        for retailer in retailers:
            db.add(retailer)
        db.commit()
        print(f"Created {len(retailers)} retailers")
        
        # Create categories
        print("Creating categories...")
        categories = create_categories()
        for category in categories:
            db.add(category)
        db.commit()
        print(f"Created {len(categories)} categories")
        
        # Create products
        print("Creating products...")
        products = create_sample_products(retailers, categories)
        for product in products:
            db.add(product)
        db.commit()
        print(f"Created {len(products)} products")
        
        # Create prices
        print("Creating price data...")
        prices = create_sample_prices(products, retailers)
        for price in prices:
            db.add(price)
        db.commit()
        print(f"Created {len(prices)} price records")
        
        print("Database seeded successfully!")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()

