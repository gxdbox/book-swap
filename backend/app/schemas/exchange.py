from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID
from decimal import Decimal


class ExchangeCreate(BaseModel):
    my_book_ids: List[UUID]
    target_book_ids: List[UUID]
    message: Optional[str] = None


class ExchangeItemResponse(BaseModel):
    id: UUID
    book_id: UUID
    owner_user_id: UUID
    receiver_user_id: UUID
    book_title: Optional[str] = None
    book_condition: Optional[str] = None
    book_points: Optional[int] = None
    
    class Config:
        from_attributes = True


class ExchangeResponse(BaseModel):
    id: UUID
    user_a_id: UUID
    user_b_id: UUID
    user_a_points: int
    user_b_points: int
    points_difference: int
    service_fee: Decimal
    payment_status: str
    status: str
    items: List[ExchangeItemResponse] = []
    created_at: datetime
    confirmed_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class ExchangeListResponse(BaseModel):
    items: List[ExchangeResponse]
    total: int
    page: int
    page_size: int
