from uuid import UUID
from typing import Any
from fastapi import FastAPI
from sqlalchemy import select, update
from fastadmin import SqlAlchemyModelAdmin
from fastadmin import fastapi_app as admin_app
from fastadmin import register, action

from endpoints import routers
from db.models import User
from context_tasks import lifespan
from core import get_password_hash, verify_password
from loader import DB
from log import logger


@register(User, sqlalchemy_sessionmaker=DB.session_factory)
class UserModelAdmin(SqlAlchemyModelAdmin):
    model = User
    pk_field = "id"
    pk_type = UUID
    list_display = ("full_name", "email", "is_active", "is_superuser", "openai_assistant_id")
    list_display_links = "email"
    list_filter = ("full_name", "email", "is_active", "is_superuser", "openai_assistant_id")
    search_fields = ("email", "full_name")
    actions = ("make_is_active", "make_is_not_active")

    async def orm_get_obj(self, id: UUID | str | int) -> Any | None:
        if id is None:
            return None
        if not isinstance(id, UUID):
            try:
                id = UUID(str(id))
            except Exception:
                return None
        sessionmaker = self.get_sessionmaker()
        async with sessionmaker() as session:
            return await session.get(self.model_cls, id)

    @action(description="Make user active")
    async def make_is_active(self, ids):
        sessionmaker = self.get_sessionmaker()
        async with sessionmaker() as session:
            try:
                query = update(User).where(User.id.in_(ids)).values(is_active=True)
                await session.execute(query)
                await session.commit()
                logger.info(f"Successfully activated {len(ids)} user(s): {ids}")
                return f"Successfully activated {len(ids)} user(s)."
            except Exception as e:
                await session.rollback()
                msg = f"Error activating users: {str(e)}"
                logger.error(msg)
                return msg

    @action(description="Make user not active")
    async def make_is_not_active(self, ids):
        sessionmaker = self.get_sessionmaker()
        async with sessionmaker() as session:
            try:
                query = update(User).where(User.id.in_(ids)).values(is_active=False)
                await session.execute(query)
                await session.commit()
                logger.info(f"Successfully deactivated {len(ids)} user(s): {ids}")
                return f"Successfully deactivated {len(ids)} user(s)."
            except Exception as e:
                await session.rollback()
                msg = f"Error deactivating users: {str(e)}"
                logger.error(msg)
                return msg

    async def authenticate(self, username: str, password: str) -> UUID | None:
        sessionmaker = self.get_sessionmaker()
        async with sessionmaker() as session:
            # hash_pass = get_password_hash(password)
            query = select(self.model_cls).filter_by(
                full_name=username,
                # hashed_password=hash_pass,
                is_superuser=True,
                is_active=True
            )
            result = await session.scalars(query)
            obj = result.first()
            if obj and verify_password(password, obj.hashed_password):
                return obj.id

    async def change_password(self, id: UUID, password: str) -> None:
        sessionmaker = self.get_sessionmaker()
        async with sessionmaker() as session:
            hash_pass = get_password_hash(password)
            query = update(self.model_cls).where(User.id.in_([id])).values(hashed_password=hash_pass)
            await session.execute(query)
            await session.commit()


app = FastAPI(lifespan=lifespan)

app.mount("/admin", admin_app)
app.include_router(routers)

logger.info("\x1b[32mAdmin panel started now!\x1b[0m")