from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import UUID
from app.core.database import get_db
from app.api.deps import get_current_active_user
from app.models.user import User
from app.schemas.book import BookResponse
from app.services.matching import get_recommendations

router = APIRouter()


@router.get("/recommendations")
async def get_book_recommendations(
    book_id: UUID = Query(..., description="要交换的书籍ID"),
    limit: int = Query(10, ge=1, le=50),
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    recommendations = await get_recommendations(db, current_user.id, book_id, limit)
    
    return {
        "recommendations": [
            {
                "book": BookResponse.model_validate(rec["book"]),
                "match_score": rec["match_score"],
                "points_difference": rec["points_difference"],
                "is_same_city": rec["is_same_city"],
                "reason": rec["reason"]
            }
            for rec in recommendations
        ]
    }
