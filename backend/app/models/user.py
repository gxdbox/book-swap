from sqlalchemy import Column, String, Integer, Boolean, DateTime, Enum, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
import enum
from app.core.database import Base


class MembershipType(str, enum.Enum):
    FREE = "free"
    BASIC = "basic"
    VIP = "vip"


class UserStatus(str, enum.Enum):
    ACTIVE = "active"
    SUSPENDED = "suspended"
    BANNED = "banned"


class User(Base):
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    phone = Column(String(20), unique=True, nullable=True, index=True)
    password_hash = Column(String(255), nullable=False)
    
    nickname = Column(String(100), nullable=True)
    avatar_url = Column(String(500), nullable=True)
    bio = Column(String(500), nullable=True)
    
    province = Column(String(50), nullable=True)
    city = Column(String(50), nullable=True, index=True)
    district = Column(String(50), nullable=True)
    address = Column(String(500), nullable=True)
    
    total_points = Column(Integer, default=0, nullable=False)
    available_points = Column(Integer, default=0, nullable=False)
    frozen_points = Column(Integer, default=0, nullable=False)
    
    credit_score = Column(Integer, default=100, nullable=False)
    total_exchanges = Column(Integer, default=0, nullable=False)
    successful_exchanges = Column(Integer, default=0, nullable=False)
    
    membership_type = Column(Enum(MembershipType), default=MembershipType.FREE, nullable=False)
    membership_expires_at = Column(DateTime(timezone=True), nullable=True)
    
    status = Column(Enum(UserStatus), default=UserStatus.ACTIVE, nullable=False, index=True)
    email_verified = Column(Boolean, default=False, nullable=False)
    phone_verified = Column(Boolean, default=False, nullable=False)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    last_login_at = Column(DateTime(timezone=True), nullable=True)
    
    __table_args__ = (
        CheckConstraint('available_points >= 0', name='check_available_points'),
        CheckConstraint('credit_score >= 0 AND credit_score <= 100', name='check_credit_score'),
    )
