"""
Category service for business logic
"""

from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.category import Category as CategoryModel
from app.schemas.category import CategoryCreate, CategoryUpdate


class CategoryService:
    """Service for category-related operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_categories(self, parent_id: Optional[int] = None) -> List[CategoryModel]:
        """Get all categories"""
        query = self.db.query(CategoryModel)
        if parent_id is not None:
            query = query.filter(CategoryModel.parent_id == parent_id)
        return query.all()
    
    def get_category(self, category_id: int) -> Optional[CategoryModel]:
        """Get a specific category"""
        return self.db.query(CategoryModel).filter(CategoryModel.id == category_id).first()
    
    def create_category(self, category_data: CategoryCreate) -> CategoryModel:
        """Create a new category"""
        category = CategoryModel(**category_data.dict())
        self.db.add(category)
        self.db.commit()
        self.db.refresh(category)
        return category
    
    def update_category(self, category_id: int, category_data: CategoryUpdate) -> Optional[CategoryModel]:
        """Update a category"""
        category = self.db.query(CategoryModel).filter(CategoryModel.id == category_id).first()
        if not category:
            return None
        
        update_data = category_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(category, field, value)
        
        self.db.commit()
        self.db.refresh(category)
        return category
    
    def delete_category(self, category_id: int) -> bool:
        """Delete a category"""
        category = self.db.query(CategoryModel).filter(CategoryModel.id == category_id).first()
        if not category:
            return False
        
        self.db.delete(category)
        self.db.commit()
        return True




