from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, CheckConstraint, UniqueConstraint, ARRAY
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from app.core.database import Base


class Review(Base):
    __tablename__ = "reviews"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    exchange_id = Column(UUID(as_uuid=True), ForeignKey("exchanges.id"), nullable=False, index=True)
    
    reviewer_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    reviewee_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    
    rating = Column(Integer, nullable=False)
    book_condition_rating = Column(Integer, nullable=True)
    packaging_rating = Column(Integer, nullable=True)
    communication_rating = Column(Integer, nullable=True)
    
    comment = Column(String(1000), nullable=True)
    tags = Column(ARRAY(String), nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    __table_args__ = (
        CheckConstraint('rating >= 1 AND rating <= 5', name='check_rating'),
        CheckConstraint(
            'book_condition_rating IS NULL OR (book_condition_rating >= 1 AND book_condition_rating <= 5)',
            name='check_book_condition_rating'
        ),
        CheckConstraint(
            'packaging_rating IS NULL OR (packaging_rating >= 1 AND packaging_rating <= 5)',
            name='check_packaging_rating'
        ),
        CheckConstraint(
            'communication_rating IS NULL OR (communication_rating >= 1 AND communication_rating <= 5)',
            name='check_communication_rating'
        ),
        UniqueConstraint('exchange_id', 'reviewer_id', name='uq_exchange_reviewer'),
    )
