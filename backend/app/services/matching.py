from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from typing import List, Dict, Any
from uuid import UUID
from app.models.book import Book
from app.models.user import User


def calculate_match_score(
    my_book: Book,
    target_book: Book,
    my_user: User,
    target_user: User
) -> float:
    points_diff = abs(my_book.points - target_book.points)
    max_points = max(my_book.points, target_book.points)
    points_score = max(0, 1 - points_diff / max_points) if max_points > 0 else 0
    
    if my_user.city and target_user.city:
        if my_user.city == target_user.city:
            location_score = 1.0
        elif my_user.province == target_user.province:
            location_score = 0.7
        else:
            location_score = 0.3
    else:
        location_score = 0.5
    
    interest_score = 0.5
    
    credit_score = min(my_user.credit_score, target_user.credit_score) / 100
    
    final_score = (
        points_score * 0.4 +
        location_score * 0.3 +
        interest_score * 0.2 +
        credit_score * 0.1
    )
    
    return final_score


async def get_recommendations(
    db: AsyncSession,
    user_id: UUID,
    book_id: UUID,
    limit: int = 10
) -> List[Dict[str, Any]]:
    result = await db.execute(select(Book).where(Book.id == book_id))
    my_book = result.scalar_one_or_none()
    
    if not my_book:
        return []
    
    result = await db.execute(select(User).where(User.id == user_id))
    my_user = result.scalar_one_or_none()
    
    if not my_user:
        return []
    
    min_points = int(my_book.points * 0.7)
    max_points = int(my_book.points * 1.3)
    
    query = select(Book).where(
        and_(
            Book.status == "available",
            Book.user_id != user_id,
            Book.points.between(min_points, max_points),
            Book.condition.in_(["new", "like_new", "very_good"])
        )
    ).limit(100)
    
    result = await db.execute(query)
    candidates = result.scalars().all()
    
    recommendations = []
    for candidate in candidates:
        result = await db.execute(select(User).where(User.id == candidate.user_id))
        target_user = result.scalar_one_or_none()
        
        if not target_user:
            continue
        
        score = calculate_match_score(my_book, candidate, my_user, target_user)
        
        recommendations.append({
            "book": candidate,
            "match_score": score,
            "points_difference": abs(my_book.points - candidate.points),
            "is_same_city": my_user.city == target_user.city if my_user.city and target_user.city else False,
            "reason": generate_match_reason(score, my_book, candidate)
        })
    
    recommendations.sort(key=lambda x: x["match_score"], reverse=True)
    return recommendations[:limit]


def generate_match_reason(score: float, my_book: Book, target_book: Book) -> str:
    if score >= 0.8:
        return "积分相近，高度匹配"
    elif score >= 0.6:
        return "品相良好，推荐交换"
    else:
        return "可以考虑交换"
