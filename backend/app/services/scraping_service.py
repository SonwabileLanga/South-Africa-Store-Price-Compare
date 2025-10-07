"""
Scraping service for managing web scraping operations
"""

import uuid
import asyncio
from datetime import datetime
from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from app.models.retailer import Retailer as RetailerModel
from app.services.retailer_service import RetailerService
from app.scrapers.base_scraper import BaseScraper
from app.scrapers.checkers_scraper import CheckersScraper
from app.scrapers.pick_n_pay_scraper import PickNPayScraper
from app.scrapers.woolworths_scraper import WoolworthsScraper


class ScrapingService:
    """Service for managing scraping operations"""
    
    def __init__(self, db: Session):
        self.db = db
        self.retailer_service = RetailerService(db)
        self.active_jobs: Dict[str, Dict[str, Any]] = {}
        self.scrapers = {
            "checkers": CheckersScraper(),
            "pick_n_pay": PickNPayScraper(),
            "woolworths": WoolworthsScraper()
        }
    
    def start_scraping_job(self, retailer_ids: Optional[List[int]] = None) -> str:
        """Start a new scraping job"""
        job_id = str(uuid.uuid4())
        
        # Get retailers to scrape
        if retailer_ids:
            retailers = [self.retailer_service.get_retailer(rid) for rid in retailer_ids]
            retailers = [r for r in retailers if r and r.is_active]
        else:
            retailers = self.retailer_service.get_retailers(active_only=True)
        
        self.active_jobs[job_id] = {
            "status": "started",
            "started_at": datetime.utcnow(),
            "retailers": [r.name for r in retailers],
            "progress": 0,
            "total_retailers": len(retailers),
            "completed_retailers": 0,
            "errors": []
        }
        
        return job_id
    
    async def run_scraping_job(self, job_id: str):
        """Run a scraping job"""
        if job_id not in self.active_jobs:
            return
        
        job = self.active_jobs[job_id]
        job["status"] = "running"
        
        try:
            # Get retailers for this job
            retailers = self.retailer_service.get_retailers(active_only=True)
            
            for i, retailer in enumerate(retailers):
                try:
                    # Get appropriate scraper
                    scraper = self.get_scraper_for_retailer(retailer.name)
                    if not scraper:
                        job["errors"].append(f"No scraper found for {retailer.name}")
                        continue
                    
                    # Run scraper
                    await scraper.scrape_products(retailer)
                    
                    job["completed_retailers"] += 1
                    job["progress"] = int((job["completed_retailers"] / job["total_retailers"]) * 100)
                    
                except Exception as e:
                    error_msg = f"Error scraping {retailer.name}: {str(e)}"
                    job["errors"].append(error_msg)
                    print(f"Scraping error: {error_msg}")
            
            job["status"] = "completed"
            job["completed_at"] = datetime.utcnow()
            
        except Exception as e:
            job["status"] = "failed"
            job["error"] = str(e)
            job["completed_at"] = datetime.utcnow()
    
    def get_scraper_for_retailer(self, retailer_name: str) -> Optional[BaseScraper]:
        """Get the appropriate scraper for a retailer"""
        retailer_name_lower = retailer_name.lower()
        
        if "checkers" in retailer_name_lower:
            return self.scrapers["checkers"]
        elif "pick" in retailer_name_lower and "pay" in retailer_name_lower:
            return self.scrapers["pick_n_pay"]
        elif "woolworths" in retailer_name_lower:
            return self.scrapers["woolworths"]
        
        return None
    
    def get_scraping_status(self, job_id: str) -> Optional[Dict[str, Any]]:
        """Get status of a scraping job"""
        return self.active_jobs.get(job_id)
    
    def get_recent_jobs(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent scraping jobs"""
        jobs = list(self.active_jobs.values())
        jobs.sort(key=lambda x: x.get("started_at", datetime.min), reverse=True)
        return jobs[:limit]
    
    def stop_scraping_job(self, job_id: str) -> bool:
        """Stop a running scraping job"""
        if job_id not in self.active_jobs:
            return False
        
        job = self.active_jobs[job_id]
        if job["status"] in ["running", "started"]:
            job["status"] = "stopped"
            job["stopped_at"] = datetime.utcnow()
        
        return True
    
    async def test_retailer_scraper(self, retailer_id: int) -> Optional[Dict[str, Any]]:
        """Test scraper for a specific retailer"""
        retailer = self.retailer_service.get_retailer(retailer_id)
        if not retailer:
            return None
        
        scraper = self.get_scraper_for_retailer(retailer.name)
        if not scraper:
            return {"error": f"No scraper found for {retailer.name}"}
        
        try:
            # Test with a small sample
            result = await scraper.test_connection(retailer)
            return {
                "retailer": retailer.name,
                "status": "success" if result else "failed",
                "message": "Connection test completed"
            }
        except Exception as e:
            return {
                "retailer": retailer.name,
                "status": "error",
                "message": str(e)
            }




