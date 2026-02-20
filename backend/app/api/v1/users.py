from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.api.deps import get_current_active_user
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdate

router = APIRouter()


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user: User = Depends(get_current_active_user)
):
    return UserResponse.model_validate(current_user)


@router.put("/me", response_model=UserResponse)
async def update_current_user(
    user_data: UserUpdate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    update_data = user_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(current_user, field, value)
    
    await db.flush()
    await db.refresh(current_user)
    
    return UserResponse.model_validate(current_user)


@router.get("/me/statistics")
async def get_user_statistics(
    current_user: User = Depends(get_current_active_user)
):
    return {
        "total_exchanges": current_user.total_exchanges,
        "successful_exchanges": current_user.successful_exchanges,
        "success_rate": (
            current_user.successful_exchanges / current_user.total_exchanges * 100
            if current_user.total_exchanges > 0 else 0
        ),
        "credit_score": current_user.credit_score,
        "available_points": current_user.available_points,
        "total_points": current_user.total_points
    }
