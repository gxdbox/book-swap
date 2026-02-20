from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException, status
from typing import List
from uuid import UUID
from decimal import Decimal
from app.models.exchange import Exchange, ExchangeItem
from app.models.book import Book
from app.schemas.exchange import ExchangeCreate


async def create_exchange(
    db: AsyncSession,
    user_id: UUID,
    exchange_data: ExchangeCreate
) -> Exchange:
    my_books = []
    for book_id in exchange_data.my_book_ids:
        result = await db.execute(select(Book).where(Book.id == book_id))
        book = result.scalar_one_or_none()
        
        if not book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Book {book_id} not found"
            )
        
        if book.user_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"You don't own book {book_id}"
            )
        
        if book.status != "available":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Book {book_id} is not available"
            )
        
        my_books.append(book)
    
    target_books = []
    target_user_id = None
    for book_id in exchange_data.target_book_ids:
        result = await db.execute(select(Book).where(Book.id == book_id))
        book = result.scalar_one_or_none()
        
        if not book:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Book {book_id} not found"
            )
        
        if book.status != "available":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Book {book_id} is not available"
            )
        
        if target_user_id is None:
            target_user_id = book.user_id
        elif target_user_id != book.user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="All target books must belong to the same user"
            )
        
        target_books.append(book)
    
    if target_user_id == user_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot exchange with yourself"
        )
    
    my_points = sum(book.points for book in my_books)
    target_points = sum(book.points for book in target_books)
    points_diff = abs(my_points - target_points)
    
    service_fee = Decimal("20.00")
    
    exchange = Exchange(
        user_a_id=user_id,
        user_b_id=target_user_id,
        user_a_points=my_points,
        user_b_points=target_points,
        points_difference=points_diff,
        service_fee=service_fee
    )
    
    db.add(exchange)
    await db.flush()
    
    for book in my_books:
        item = ExchangeItem(
            exchange_id=exchange.id,
            book_id=book.id,
            owner_user_id=user_id,
            receiver_user_id=target_user_id,
            book_title=book.title,
            book_condition=book.condition,
            book_points=book.points
        )
        db.add(item)
        book.status = "reserved"
    
    for book in target_books:
        item = ExchangeItem(
            exchange_id=exchange.id,
            book_id=book.id,
            owner_user_id=target_user_id,
            receiver_user_id=user_id,
            book_title=book.title,
            book_condition=book.condition,
            book_points=book.points
        )
        db.add(item)
        book.status = "reserved"
    
    await db.flush()
    await db.refresh(exchange)
    
    return exchange


async def get_user_exchanges(
    db: AsyncSession,
    user_id: UUID,
    page: int = 1,
    page_size: int = 20
) -> tuple[List[Exchange], int]:
    from sqlalchemy import func, or_
    
    query = select(Exchange).where(
        or_(Exchange.user_a_id == user_id, Exchange.user_b_id == user_id)
    )
    
    count_query = select(func.count()).select_from(query.subquery())
    total = await db.scalar(count_query)
    
    query = query.order_by(Exchange.created_at.desc())
    query = query.offset((page - 1) * page_size).limit(page_size)
    
    result = await db.execute(query)
    exchanges = result.scalars().all()
    
    return list(exchanges), total or 0
