from fastapi import APIRouter
from app.api.v1 import auth, users, books, matching, exchanges

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["认证"])
api_router.include_router(users.router, prefix="/users", tags=["用户"])
api_router.include_router(books.router, prefix="/books", tags=["书籍"])
api_router.include_router(matching.router, prefix="/matching", tags=["匹配"])
api_router.include_router(exchanges.router, prefix="/exchanges", tags=["交换"])
