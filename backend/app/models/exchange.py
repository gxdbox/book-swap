from sqlalchemy import Column, String, Integer, DateTime, Enum, DECIMAL, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid
import enum
from app.core.database import Base


class PaymentStatus(str, enum.Enum):
    PENDING = "pending"
    PAID = "paid"
    REFUNDED = "refunded"


class ExchangeStatus(str, enum.Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    SHIPPING = "shipping"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    DISPUTED = "disputed"


class Exchange(Base):
    __tablename__ = "exchanges"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    user_a_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    user_b_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    
    user_a_points = Column(Integer, nullable=False)
    user_b_points = Column(Integer, nullable=False)
    points_difference = Column(Integer, default=0, nullable=False)
    
    service_fee = Column(DECIMAL(10, 2), default=0, nullable=False)
    payment_status = Column(Enum(PaymentStatus), default=PaymentStatus.PENDING, nullable=False)
    
    user_a_tracking_no = Column(String(100), nullable=True)
    user_b_tracking_no = Column(String(100), nullable=True)
    user_a_shipped_at = Column(DateTime(timezone=True), nullable=True)
    user_b_shipped_at = Column(DateTime(timezone=True), nullable=True)
    user_a_received_at = Column(DateTime(timezone=True), nullable=True)
    user_b_received_at = Column(DateTime(timezone=True), nullable=True)
    
    status = Column(Enum(ExchangeStatus), default=ExchangeStatus.PENDING, nullable=False, index=True)
    
    user_a_rating = Column(Integer, nullable=True)
    user_b_rating = Column(Integer, nullable=True)
    user_a_review = Column(String(1000), nullable=True)
    user_b_review = Column(String(1000), nullable=True)
    
    dispute_reason = Column(String(1000), nullable=True)
    dispute_resolved_at = Column(DateTime(timezone=True), nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, index=True)
    confirmed_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    cancelled_at = Column(DateTime(timezone=True), nullable=True)
    
    items = relationship("ExchangeItem", back_populates="exchange", cascade="all, delete-orphan")
    
    __table_args__ = (
        CheckConstraint('user_a_id != user_b_id', name='check_different_users'),
        CheckConstraint(
            '(user_a_rating IS NULL OR (user_a_rating >= 1 AND user_a_rating <= 5)) AND '
            '(user_b_rating IS NULL OR (user_b_rating >= 1 AND user_b_rating <= 5))',
            name='check_rating'
        ),
    )


class ExchangeItem(Base):
    __tablename__ = "exchange_items"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    exchange_id = Column(UUID(as_uuid=True), ForeignKey("exchanges.id", ondelete="CASCADE"), nullable=False, index=True)
    book_id = Column(UUID(as_uuid=True), ForeignKey("books.id"), nullable=False, index=True)
    
    owner_user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    receiver_user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    
    book_title = Column(String(500), nullable=True)
    book_condition = Column(String(20), nullable=True)
    book_points = Column(Integer, nullable=True)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    exchange = relationship("Exchange", back_populates="items")
