"""
Scraping schemas for API serialization
"""

from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


class ScrapingJob(BaseModel):
    """Schema for scraping job response"""
    job_id: str
    status: str
    message: str


class ScrapingStatus(BaseModel):
    """Schema for scraping job status"""
    job_id: str
    status: str
    started_at: datetime
    completed_at: Optional[datetime] = None
    progress: int = 0
    total_retailers: int = 0
    completed_retailers: int = 0
    errors: List[str] = []
    message: Optional[str] = None


class ScrapingResult(BaseModel):
    """Schema for scraping result"""
    retailer: str
    products_scraped: int
    success: bool
    errors: List[str] = []
    duration_seconds: float




