from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from db.models import User
from core import get_password_hash
from loader import DB
from log import logger


class UserModel(BaseModel):
    model_config = {
        "from_attributes": True,
    }
    id: UUID
    email: str
    full_name: str
    hash_password: str
    is_superuser: bool = False
    is_active: Optional[bool] = True
    openai_assistant_id: Optional[str] = None

    @classmethod
    async def create_user(
            cls,
            email: str,
            full_name: str,
            password: str,
            is_superuser: Optional[bool] = False,
            is_active: Optional[bool] = True,
            openai_assistant_id: Optional[str] = None
    ):
        try:
            hash_pass = get_password_hash(password)
            user = await User.create_user(
                session_factory=DB.session_factory,
                email=email,
                full_name=full_name,
                password=hash_pass,
                is_superuser=is_superuser,
                is_active=is_active,
                openai_assistant_id=openai_assistant_id,
            )
            logger.info(f"CREATED USER: {user}")
            return user
        except Exception as e:
            logger.error(e)
