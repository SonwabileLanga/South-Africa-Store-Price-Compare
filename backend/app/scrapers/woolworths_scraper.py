"""
Woolworths Online scraper
"""

import asyncio
from typing import List, Dict, Any, Optional
from playwright.async_api import Page
from app.scrapers.base_scraper import BaseScraper


class WoolworthsScraper(BaseScraper):
    """Scraper for Woolworths Online store"""
    
    def __init__(self):
        super().__init__()
        self.base_url = "https://www.woolworths.co.za"
        self.search_url = "https://www.woolworths.co.za/search"
    
    async def scrape_products(self, retailer) -> List[Dict[str, Any]]:
        """Scrape products from Woolworths Online"""
        products = []
        page = await self.create_page()
        
        try:
            # Navigate to the main page
            await page.goto(self.base_url, timeout=self.timeout)
            await page.wait_for_load_state("networkidle")
            
            # Get product categories
            categories = await self.get_categories(page)
            
            for category in categories[:5]:  # Limit to first 5 categories
                category_products = await self.scrape_category_products(page, category)
                products.extend(category_products)
                
                # Add delay between categories
                await asyncio.sleep(2)
            
        except Exception as e:
            print(f"Error scraping Woolworths: {str(e)}")
        finally:
            await page.close()
        
        return products
    
    async def get_categories(self, page: Page) -> List[Dict[str, str]]:
        """Get product categories"""
        try:
            # Look for category navigation
            category_elements = await page.query_selector_all('a[href*="/category/"], a[href*="/department/"], .category-link, .nav-link')
            categories = []
            
            for element in category_elements:
                href = await element.get_attribute("href")
                text = await element.text_content()
                
                if href and text and len(text.strip()) > 0:
                    categories.append({
                        "name": self.clean_text(text),
                        "url": href if href.startswith("http") else f"{self.base_url}{href}"
                    })
            
            return categories[:10]  # Limit categories
            
        except Exception as e:
            print(f"Error getting categories: {str(e)}")
            return []
    
    async def scrape_category_products(self, page: Page, category: Dict[str, str]) -> List[Dict[str, Any]]:
        """Scrape products from a specific category"""
        products = []
        
        try:
            await page.goto(category["url"], timeout=self.timeout)
            await page.wait_for_load_state("networkidle")
            
            # Wait for products to load
            await page.wait_for_selector('.product-item, .product-card, .product-tile, [data-testid="product"]', timeout=10000)
            
            # Get product elements
            product_elements = await page.query_selector_all('.product-item, .product-card, .product-tile, [data-testid="product"]')
            
            for element in product_elements[:20]:  # Limit products per category
                try:
                    product_data = await self.extract_product_data(element, category["name"])
                    if product_data:
                        products.append(product_data)
                except Exception as e:
                    print(f"Error extracting product: {str(e)}")
                    continue
            
        except Exception as e:
            print(f"Error scraping category {category['name']}: {str(e)}")
        
        return products
    
    async def extract_product_data(self, element, category_name: str) -> Optional[Dict[str, Any]]:
        """Extract product data from a product element"""
        try:
            # Product name
            name_element = await element.query_selector('h3, h4, .product-name, .product-title, .title')
            name = await name_element.text_content() if name_element else None
            
            if not name:
                return None
            
            # Price
            price_element = await element.query_selector('.price, .product-price, .current-price, .price-now')
            price_text = await price_element.text_content() if price_element else None
            price = self.clean_price(price_text) if price_text else None
            
            # Original price (for discounts)
            original_price_element = await element.query_selector('.original-price, .was-price, .old-price, .price-was')
            original_price_text = await original_price_element.text_content() if original_price_element else None
            original_price = self.clean_price(original_price_text) if original_price_text else None
            
            # Image
            img_element = await element.query_selector('img')
            image_url = await img_element.get_attribute("src") if img_element else None
            if image_url and not image_url.startswith("http"):
                image_url = f"{self.base_url}{image_url}"
            
            # Product URL
            link_element = await element.query_selector('a')
            product_url = await link_element.get_attribute("href") if link_element else None
            if product_url and not product_url.startswith("http"):
                product_url = f"{self.base_url}{product_url}"
            
            # Brand
            brand_element = await element.query_selector('.brand, .product-brand, .manufacturer, .label')
            brand = await brand_element.text_content() if brand_element else None
            
            # Size/Unit
            size_element = await element.query_selector('.size, .unit, .weight, .volume, .pack-size')
            size = await size_element.text_content() if size_element else None
            
            # Description
            desc_element = await element.query_selector('.description, .product-description, .short-description')
            description = await desc_element.text_content() if desc_element else None
            
            # Calculate discount
            discount_percentage = None
            is_on_sale = False
            if original_price and price and original_price > price:
                discount_percentage = self.extract_discount_percentage(original_price, price)
                is_on_sale = True
            
            return {
                "name": self.clean_text(name),
                "description": self.clean_text(description) if description else None,
                "brand": self.clean_text(brand) if brand else None,
                "barcode": None,
                "sku": None,
                "image_url": image_url,
                "unit": None,
                "size": self.clean_text(size) if size else None,
                "retailer_id": None,  # Will be set by the service
                "category_name": category_name,
                "price": price,
                "original_price": original_price,
                "discount_percentage": discount_percentage,
                "is_on_sale": is_on_sale,
                "product_url": product_url
            }
            
        except Exception as e:
            print(f"Error extracting product data: {str(e)}")
            return None
    
    async def test_connection(self, retailer) -> bool:
        """Test connection to Woolworths Online"""
        page = await self.create_page()
        
        try:
            response = await page.goto(self.base_url, timeout=self.timeout)
            return response and response.status == 200
        except Exception as e:
            print(f"Connection test failed: {str(e)}")
            return False
        finally:
            await page.close()




