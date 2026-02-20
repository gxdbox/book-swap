from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID
from decimal import Decimal


class BookImageCreate(BaseModel):
    image_url: str
    image_type: str = "condition"
    sort_order: int = 0


class BookImageResponse(BookImageCreate):
    id: UUID
    book_id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


class BookBase(BaseModel):
    isbn: Optional[str] = None
    title: str = Field(..., min_length=1, max_length=500)
    author: Optional[str] = None
    publisher: Optional[str] = None
    publish_year: Optional[int] = None
    category: Optional[str] = None
    original_price: Optional[Decimal] = None
    description: Optional[str] = None


class BookCreate(BookBase):
    condition: str = Field(..., pattern="^(new|like_new|very_good|good|acceptable)$")
    condition_description: Optional[str] = None
    has_notes: bool = False
    has_damage: bool = False


class BookUpdate(BaseModel):
    title: Optional[str] = None
    condition: Optional[str] = None
    condition_description: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None


class BookResponse(BookBase):
    id: UUID
    user_id: UUID
    condition: str
    condition_description: Optional[str] = None
    has_notes: bool
    has_damage: bool
    points: int
    rarity_factor: Decimal
    status: str
    is_featured: bool
    view_count: int
    like_count: int
    location_city: Optional[str] = None
    cover_image_url: Optional[str] = None
    images: List[BookImageResponse] = []
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class BookListResponse(BaseModel):
    items: List[BookResponse]
    total: int
    page: int
    page_size: int
    total_pages: int
