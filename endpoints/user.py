from fastapi import APIRouter
from typing import Optional
from models import UserModel
from log import logger


user_router = APIRouter()


@user_router.get("/create_user")
async def create_user(
        email: str,
        full_name: str,
        password: str,
        is_superuser: Optional[bool] = None,
):
    try:
        user = await UserModel.create_user(
            email=email,
            full_name=full_name,
            password=password,
            is_superuser=is_superuser,
        )
        return user
    except Exception as e:
        logger.error(e)
