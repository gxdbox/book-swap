from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.user import UserCreate, UserLogin, TokenResponse, UserResponse
from app.services.auth import register_user, authenticate_user, create_tokens

router = APIRouter()


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserCreate,
    db: AsyncSession = Depends(get_db)
):
    user = await register_user(db, user_data)
    tokens = create_tokens(user)
    
    return TokenResponse(
        **tokens,
        user=UserResponse.model_validate(user)
    )


@router.post("/login", response_model=TokenResponse)
async def login(
    login_data: UserLogin,
    db: AsyncSession = Depends(get_db)
):
    user = await authenticate_user(db, login_data)
    tokens = create_tokens(user)
    
    return TokenResponse(
        **tokens,
        user=UserResponse.model_validate(user)
    )


@router.post("/logout")
async def logout():
    return {"message": "Logged out successfully"}
