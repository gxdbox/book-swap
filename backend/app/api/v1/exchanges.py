from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.api.deps import get_current_active_user
from app.models.user import User
from app.schemas.exchange import ExchangeCreate, ExchangeResponse, ExchangeListResponse
from app.services.exchange import create_exchange, get_user_exchanges
import math

router = APIRouter()


@router.post("", response_model=ExchangeResponse, status_code=201)
async def create_new_exchange(
    exchange_data: ExchangeCreate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    exchange = await create_exchange(db, current_user.id, exchange_data)
    return ExchangeResponse.model_validate(exchange)


@router.get("", response_model=ExchangeListResponse)
async def list_user_exchanges(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    exchanges, total = await get_user_exchanges(db, current_user.id, page, page_size)
    
    return ExchangeListResponse(
        items=[ExchangeResponse.model_validate(exchange) for exchange in exchanges],
        total=total,
        page=page,
        page_size=math.ceil(total / page_size) if total > 0 else 0
    )
