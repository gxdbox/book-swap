from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List
from uuid import UUID
from app.core.database import get_db
from app.api.deps import get_current_active_user
from app.models.user import User
from app.schemas.book import BookCreate, BookUpdate, BookResponse, BookListResponse
from app.services.book import create_book, get_book, get_books, update_book, delete_book
import math

router = APIRouter()


@router.post("", response_model=BookResponse, status_code=201)
async def create_new_book(
    book_data: BookCreate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    book = await create_book(db, current_user.id, book_data, current_user.city)
    return BookResponse.model_validate(book)


@router.get("", response_model=BookListResponse)
async def list_books(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    category: Optional[str] = None,
    condition: Optional[List[str]] = Query(None),
    min_points: Optional[int] = None,
    max_points: Optional[int] = None,
    city: Optional[str] = None,
    search: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    books, total = await get_books(
        db,
        page=page,
        page_size=page_size,
        category=category,
        condition=condition,
        min_points=min_points,
        max_points=max_points,
        city=city,
        search=search
    )
    
    return BookListResponse(
        items=[BookResponse.model_validate(book) for book in books],
        total=total,
        page=page,
        page_size=page_size,
        total_pages=math.ceil(total / page_size) if total > 0 else 0
    )


@router.get("/{book_id}", response_model=BookResponse)
async def get_book_detail(
    book_id: UUID,
    db: AsyncSession = Depends(get_db)
):
    book = await get_book(db, book_id)
    return BookResponse.model_validate(book)


@router.put("/{book_id}", response_model=BookResponse)
async def update_book_info(
    book_id: UUID,
    book_data: BookUpdate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    book = await update_book(db, book_id, current_user.id, book_data)
    return BookResponse.model_validate(book)


@router.delete("/{book_id}", status_code=204)
async def delete_book_by_id(
    book_id: UUID,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    await delete_book(db, book_id, current_user.id)
    return None
