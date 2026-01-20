from fastapi import APIRouter
from sqlalchemy import text
from models import HealthCheckResponse
from loader import DB
from log import logger


health_check_router = APIRouter()


@health_check_router.get("/health", response_model=HealthCheckResponse)
async def ready():
    try:
        async with DB.session_factory() as session:
            response = await session.execute(text("SELECT 1"))
            health = bool(response.scalar() == 1)
            return HealthCheckResponse(db=health)
    except Exception as e:
        logger.exception(e)
        return HealthCheckResponse(**{"db": False, "error": str(e)})
