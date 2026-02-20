from sqlalchemy import Column, String, Integer, DateTime, Enum, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
import enum
from app.core.database import Base


class WishlistStatus(str, enum.Enum):
    ACTIVE = "active"
    MATCHED = "matched"
    CANCELLED = "cancelled"


class Wishlist(Base):
    __tablename__ = "wishlist"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    
    isbn = Column(String(13), nullable=True, index=True)
    title = Column(String(500), nullable=True)
    author = Column(String(200), nullable=True)
    
    min_condition = Column(String(20), default="good", nullable=False)
    max_points = Column(Integer, nullable=True)
    
    status = Column(Enum(WishlistStatus), default=WishlistStatus.ACTIVE, nullable=False, index=True)
    matched_book_id = Column(UUID(as_uuid=True), ForeignKey("books.id"), nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    matched_at = Column(DateTime(timezone=True), nullable=True)
    
    __table_args__ = (
        UniqueConstraint('user_id', 'isbn', name='uq_user_isbn'),
    )
