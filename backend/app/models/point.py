from sqlalchemy import Column, String, Integer, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
import enum
from app.core.database import Base


class PointsType(str, enum.Enum):
    EARN = "earn"
    SPEND = "spend"
    FREEZE = "freeze"
    UNFREEZE = "unfreeze"
    EXPIRE = "expire"


class UserPoint(Base):
    __tablename__ = "user_points"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    
    points_change = Column(Integer, nullable=False)
    points_type = Column(Enum(PointsType), nullable=False)
    
    related_book_id = Column(UUID(as_uuid=True), ForeignKey("books.id"), nullable=True)
    related_exchange_id = Column(UUID(as_uuid=True), ForeignKey("exchanges.id"), nullable=True)
    
    description = Column(String(500), nullable=True)
    balance_after = Column(Integer, nullable=False)
    
    expires_at = Column(DateTime(timezone=True), nullable=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, index=True)
