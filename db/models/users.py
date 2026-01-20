import uuid

from sqlalchemy import Boolean, String, Text, select
from sqlalchemy.orm import Mapped, mapped_column
from db import BaseDB
from log import logger


class User(BaseDB):
    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(length=255), nullable=False, unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(length=255), nullable=False)
    full_name: Mapped[str] = mapped_column(String(length=255), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    is_superuser: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    openai_assistant_id: Mapped[str | None] = mapped_column(Text, nullable=True)

    def __str__(self):
        return self.full_name

    @classmethod
    async def create_user(
            cls,
            session_factory,
            email: str,
            full_name: str,
            password: str,
            is_superuser: bool,
            is_active: bool,
            openai_assistant_id: str

    ):
        try:
            async with session_factory() as s:
                existing_user = await s.execute(select(User).filter_by(full_name=full_name))
                if existing_user.scalar() is not None:
                    raise ValueError("Пользователь с таким именем уже существует")
                user = User(
                    email=email,
                    full_name=full_name,
                    hashed_password=password,
                    is_superuser=is_superuser,
                    is_active=is_active,
                    openai_assistant_id=openai_assistant_id,
                )
                s.add(user)
                await s.commit()
                return user
        except Exception as e:
            logger.exception(f"DB: {e}")

