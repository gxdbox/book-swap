from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_, or_
from fastapi import HTTPException, status
from typing import Optional, List
from uuid import UUID
from app.models.book import Book, BookCondition
from app.schemas.book import BookCreate, BookUpdate


def calculate_book_points(book: BookCreate) -> int:
    condition_factors = {
        "new": 1.0,
        "like_new": 0.85,
        "very_good": 0.7,
        "good": 0.5,
        "acceptable": 0.3
    }
    
    if not book.original_price:
        return 10
    
    factor = condition_factors.get(book.condition, 0.5)
    points = int(float(book.original_price) * factor)
    
    return max(points, 1)


async def create_book(db: AsyncSession, user_id: UUID, book_data: BookCreate, city: Optional[str] = None) -> Book:
    from sqlalchemy.orm import selectinload
    
    points = calculate_book_points(book_data)
    
    book = Book(
        user_id=user_id,
        isbn=book_data.isbn,
        title=book_data.title,
        author=book_data.author,
        publisher=book_data.publisher,
        publish_year=book_data.publish_year,
        category=book_data.category,
        original_price=book_data.original_price,
        description=book_data.description,
        condition=book_data.condition,
        condition_description=book_data.condition_description,
        has_notes=book_data.has_notes,
        has_damage=book_data.has_damage,
        points=points,
        location_city=city
    )
    
    db.add(book)
    await db.flush()
    await db.refresh(book, ['images'])
    
    return book


async def get_book(db: AsyncSession, book_id: UUID) -> Book:
    from sqlalchemy.orm import selectinload
    
    result = await db.execute(
        select(Book)
        .options(selectinload(Book.images))
        .where(Book.id == book_id)
    )
    book = result.scalar_one_or_none()
    
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )
    
    book.view_count += 1
    await db.flush()
    
    return book


async def get_books(
    db: AsyncSession,
    page: int = 1,
    page_size: int = 20,
    category: Optional[str] = None,
    condition: Optional[List[str]] = None,
    min_points: Optional[int] = None,
    max_points: Optional[int] = None,
    city: Optional[str] = None,
    search: Optional[str] = None,
    status: str = "available"
) -> tuple[List[Book], int]:
    query = select(Book).where(Book.status == status)
    
    if category:
        query = query.where(Book.category == category)
    
    if condition:
        query = query.where(Book.condition.in_(condition))
    
    if min_points:
        query = query.where(Book.points >= min_points)
    
    if max_points:
        query = query.where(Book.points <= max_points)
    
    if city:
        query = query.where(Book.location_city == city)
    
    if search:
        query = query.where(
            or_(
                Book.title.ilike(f"%{search}%"),
                Book.author.ilike(f"%{search}%")
            )
        )
    
    from sqlalchemy.orm import selectinload
    
    count_query = select(func.count()).select_from(query.subquery())
    total = await db.scalar(count_query)
    
    query = query.options(selectinload(Book.images))
    query = query.order_by(Book.created_at.desc())
    query = query.offset((page - 1) * page_size).limit(page_size)
    
    result = await db.execute(query)
    books = result.scalars().all()
    
    return list(books), total or 0


async def update_book(db: AsyncSession, book_id: UUID, user_id: UUID, book_data: BookUpdate) -> Book:
    book = await get_book(db, book_id)
    
    if book.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this book"
        )
    
    update_data = book_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(book, field, value)
    
    await db.flush()
    await db.refresh(book, ['images'])
    
    return book


async def delete_book(db: AsyncSession, book_id: UUID, user_id: UUID):
    book = await get_book(db, book_id)
    
    if book.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this book"
        )
    
    if book.status != "available":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete book that is not available"
        )
    
    await db.delete(book)
    await db.flush()
