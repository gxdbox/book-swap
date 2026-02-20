from sqlalchemy import Column, String, Integer, Boolean, DateTime, Enum, DECIMAL, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
import enum
from app.core.database import Base


class BookCondition(str, enum.Enum):
    NEW = "new"
    LIKE_NEW = "like_new"
    VERY_GOOD = "very_good"
    GOOD = "good"
    ACCEPTABLE = "acceptable"


class BookStatus(str, enum.Enum):
    AVAILABLE = "available"
    RESERVED = "reserved"
    EXCHANGED = "exchanged"
    REMOVED = "removed"


class Book(Base):
    __tablename__ = "books"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    
    isbn = Column(String(13), nullable=True, index=True)
    title = Column(String(500), nullable=False)
    author = Column(String(200), nullable=True)
    publisher = Column(String(200), nullable=True)
    publish_year = Column(Integer, nullable=True)
    category = Column(String(100), nullable=True, index=True)
    
    douban_id = Column(String(50), nullable=True)
    douban_rating = Column(DECIMAL(3, 1), nullable=True)
    douban_url = Column(String(500), nullable=True)
    
    original_price = Column(DECIMAL(10, 2), nullable=True)
    cover_image_url = Column(String(500), nullable=True)
    description = Column(String(2000), nullable=True)
    
    condition = Column(Enum(BookCondition), nullable=False)
    condition_description = Column(String(500), nullable=True)
    has_notes = Column(Boolean, default=False, nullable=False)
    has_damage = Column(Boolean, default=False, nullable=False)
    
    points = Column(Integer, nullable=False)
    rarity_factor = Column(DECIMAL(3, 2), default=1.0, nullable=False)
    
    status = Column(Enum(BookStatus), default=BookStatus.AVAILABLE, nullable=False, index=True)
    is_featured = Column(Boolean, default=False, nullable=False)
    view_count = Column(Integer, default=0, nullable=False)
    like_count = Column(Integer, default=0, nullable=False)
    
    location_province = Column(String(50), nullable=True)
    location_city = Column(String(50), nullable=True, index=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, index=True)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    exchanged_at = Column(DateTime(timezone=True), nullable=True)
    
    images = relationship("BookImage", back_populates="book", cascade="all, delete-orphan")
    
    __table_args__ = (
        CheckConstraint('points > 0', name='check_points'),
    )


class BookImage(Base):
    __tablename__ = "book_images"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    book_id = Column(UUID(as_uuid=True), ForeignKey("books.id", ondelete="CASCADE"), nullable=False, index=True)
    
    image_url = Column(String(500), nullable=False)
    image_type = Column(String(20), default="condition", nullable=False)
    sort_order = Column(Integer, default=0, nullable=False)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    book = relationship("Book", back_populates="images")
