"""
Base scraper class for all retailer scrapers
"""

import asyncio
import re
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from playwright.async_api import async_playwright, Browser, Page
from app.core.config import settings


class BaseScraper(ABC):
    """Base class for all retailer scrapers"""
    
    def __init__(self):
        self.browser: Optional[Browser] = None
        self.user_agent = settings.USER_AGENT
        self.timeout = 30000  # 30 seconds
    
    async def __aenter__(self):
        """Async context manager entry"""
        await self.start_browser()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit"""
        await self.close_browser()
    
    async def start_browser(self):
        """Start the browser"""
        playwright = await async_playwright().start()
        self.browser = await playwright.chromium.launch(
            headless=True,
            args=[
                '--no-sandbox',
                '--disable-dev-shm-usage',
                '--disable-gpu',
                '--disable-web-security',
                '--disable-features=VizDisplayCompositor'
            ]
        )
    
    async def close_browser(self):
        """Close the browser"""
        if self.browser:
            await self.browser.close()
    
    async def create_page(self) -> Page:
        """Create a new page with proper configuration"""
        if not self.browser:
            await self.start_browser()
        
        page = await self.browser.new_page()
        await page.set_user_agent(self.user_agent)
        await page.set_viewport_size({"width": 1920, "height": 1080})
        
        # Set extra headers
        await page.set_extra_http_headers({
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.5",
            "Accept-Encoding": "gzip, deflate",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
        })
        
        return page
    
    def clean_price(self, price_text: str) -> Optional[float]:
        """Clean and extract price from text"""
        if not price_text:
            return None
        
        # Remove currency symbols and extra text
        price_text = re.sub(r'[^\d.,]', '', price_text)
        
        # Handle different decimal separators
        if ',' in price_text and '.' in price_text:
            # Assume comma is thousands separator
            price_text = price_text.replace(',', '')
        elif ',' in price_text:
            # Assume comma is decimal separator
            price_text = price_text.replace(',', '.')
        
        try:
            return float(price_text)
        except ValueError:
            return None
    
    def clean_text(self, text: str) -> str:
        """Clean text content"""
        if not text:
            return ""
        
        # Remove extra whitespace and normalize
        text = re.sub(r'\s+', ' ', text.strip())
        return text
    
    def extract_discount_percentage(self, original_price: float, current_price: float) -> Optional[float]:
        """Calculate discount percentage"""
        if not original_price or not current_price or original_price <= 0:
            return None
        
        discount = ((original_price - current_price) / original_price) * 100
        return round(discount, 2) if discount > 0 else None
    
    @abstractmethod
    async def scrape_products(self, retailer) -> List[Dict[str, Any]]:
        """Scrape products from the retailer"""
        pass
    
    @abstractmethod
    async def test_connection(self, retailer) -> bool:
        """Test connection to the retailer's website"""
        pass
    
    async def scrape_with_retry(self, page: Page, url: str, max_retries: int = 3) -> Optional[Page]:
        """Scrape a page with retry logic"""
        for attempt in range(max_retries):
            try:
                response = await page.goto(url, timeout=self.timeout, wait_until="networkidle")
                if response and response.status == 200:
                    return page
            except Exception as e:
                print(f"Attempt {attempt + 1} failed for {url}: {str(e)}")
                if attempt < max_retries - 1:
                    await asyncio.sleep(2 ** attempt)  # Exponential backoff
                else:
                    raise e
        
        return None




