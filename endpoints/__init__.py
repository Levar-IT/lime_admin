from fastapi import APIRouter
from .health_check import health_check_router
from .user import user_router

routers = APIRouter()
routers.include_router(health_check_router)
routers.include_router(user_router)

__all__ = [
    "routers"
]