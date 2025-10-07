"""
Retailer service for business logic
"""

from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.retailer import Retailer as RetailerModel
from app.schemas.retailer import RetailerCreate, RetailerUpdate


class RetailerService:
    """Service for retailer-related operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_retailers(self, active_only: bool = True) -> List[RetailerModel]:
        """Get all retailers"""
        query = self.db.query(RetailerModel)
        if active_only:
            query = query.filter(RetailerModel.is_active == True)
        return query.all()
    
    def get_retailer(self, retailer_id: int) -> Optional[RetailerModel]:
        """Get a specific retailer"""
        return self.db.query(RetailerModel).filter(RetailerModel.id == retailer_id).first()
    
    def create_retailer(self, retailer_data: RetailerCreate) -> RetailerModel:
        """Create a new retailer"""
        retailer = RetailerModel(**retailer_data.dict())
        self.db.add(retailer)
        self.db.commit()
        self.db.refresh(retailer)
        return retailer
    
    def update_retailer(self, retailer_id: int, retailer_data: RetailerUpdate) -> Optional[RetailerModel]:
        """Update a retailer"""
        retailer = self.db.query(RetailerModel).filter(RetailerModel.id == retailer_id).first()
        if not retailer:
            return None
        
        update_data = retailer_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(retailer, field, value)
        
        self.db.commit()
        self.db.refresh(retailer)
        return retailer
    
    def delete_retailer(self, retailer_id: int) -> bool:
        """Delete a retailer (soft delete)"""
        retailer = self.db.query(RetailerModel).filter(RetailerModel.id == retailer_id).first()
        if not retailer:
            return False
        
        retailer.is_active = False
        self.db.commit()
        return True




