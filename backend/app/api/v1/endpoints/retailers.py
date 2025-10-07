"""
Retailer API endpoints
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.retailer import Retailer, RetailerCreate, RetailerUpdate
from app.services.retailer_service import RetailerService

router = APIRouter()


@router.get("/", response_model=List[Retailer])
async def get_retailers(
    active_only: bool = True,
    db: Session = Depends(get_db)
):
    """Get all retailers"""
    service = RetailerService(db)
    retailers = service.get_retailers(active_only=active_only)
    return retailers


@router.get("/{retailer_id}", response_model=Retailer)
async def get_retailer(
    retailer_id: int,
    db: Session = Depends(get_db)
):
    """Get a specific retailer"""
    service = RetailerService(db)
    retailer = service.get_retailer(retailer_id)
    if not retailer:
        raise HTTPException(status_code=404, detail="Retailer not found")
    return retailer


@router.post("/", response_model=Retailer)
async def create_retailer(
    retailer: RetailerCreate,
    db: Session = Depends(get_db)
):
    """Create a new retailer"""
    service = RetailerService(db)
    return service.create_retailer(retailer)


@router.put("/{retailer_id}", response_model=Retailer)
async def update_retailer(
    retailer_id: int,
    retailer: RetailerUpdate,
    db: Session = Depends(get_db)
):
    """Update a retailer"""
    service = RetailerService(db)
    updated_retailer = service.update_retailer(retailer_id, retailer)
    if not updated_retailer:
        raise HTTPException(status_code=404, detail="Retailer not found")
    return updated_retailer


@router.delete("/{retailer_id}")
async def delete_retailer(
    retailer_id: int,
    db: Session = Depends(get_db)
):
    """Delete a retailer"""
    service = RetailerService(db)
    success = service.delete_retailer(retailer_id)
    if not success:
        raise HTTPException(status_code=404, detail="Retailer not found")
    return {"message": "Retailer deleted successfully"}




