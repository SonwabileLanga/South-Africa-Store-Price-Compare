"""
Scraping API endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.services.scraping_service import ScrapingService
from app.schemas.scraping import ScrapingJob, ScrapingStatus

router = APIRouter()


@router.post("/start", response_model=ScrapingJob)
async def start_scraping(
    retailer_ids: Optional[List[int]] = None,
    background_tasks: BackgroundTasks = BackgroundTasks(),
    db: Session = Depends(get_db)
):
    """Start scraping job for specified retailers"""
    service = ScrapingService(db)
    
    # Start scraping in background
    job_id = service.start_scraping_job(retailer_ids)
    background_tasks.add_task(service.run_scraping_job, job_id)
    
    return ScrapingJob(
        job_id=job_id,
        status="started",
        message="Scraping job started successfully"
    )


@router.get("/status/{job_id}", response_model=ScrapingStatus)
async def get_scraping_status(
    job_id: str,
    db: Session = Depends(get_db)
):
    """Get status of a scraping job"""
    service = ScrapingService(db)
    status = service.get_scraping_status(job_id)
    if not status:
        raise HTTPException(status_code=404, detail="Scraping job not found")
    return status


@router.get("/jobs", response_model=List[ScrapingJob])
async def get_scraping_jobs(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get recent scraping jobs"""
    service = ScrapingService(db)
    jobs = service.get_recent_jobs(limit)
    return jobs


@router.post("/stop/{job_id}")
async def stop_scraping_job(
    job_id: str,
    db: Session = Depends(get_db)
):
    """Stop a running scraping job"""
    service = ScrapingService(db)
    success = service.stop_scraping_job(job_id)
    if not success:
        raise HTTPException(status_code=404, detail="Scraping job not found")
    return {"message": "Scraping job stopped successfully"}


@router.get("/retailers/{retailer_id}/test")
async def test_retailer_scraper(
    retailer_id: int,
    db: Session = Depends(get_db)
):
    """Test scraper for a specific retailer"""
    service = ScrapingService(db)
    result = service.test_retailer_scraper(retailer_id)
    if not result:
        raise HTTPException(status_code=404, detail="Retailer not found")
    return result




