from typing import Optional
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine, async_sessionmaker, AsyncSession
from db import BaseDB


class DatabaseManager:
    _instance: Optional["DatabaseManager"] = None

    def __new__(cls, db_url: str = None):
        """
        Реализует паттерн Singleton.

        - Если экземпляр уже создан, возвращает его.
        - Если экземпляр ещё не создан, требует db_url и создаёт новый объект, отмечая его
          как неинициализированный (локально через _initialized), чтобы __init__ выполнил
          фактическую инициализацию.
        """
        if cls._instance is None:
            if db_url is None:
                raise ValueError("First initialization requires db_url")
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self, db_url: str = None, **engine_kwargs):
        """
        Инициализация движка и фабрики сессий.

        Аргументы:
        - db_url: str — URL подключения к базе данных (требуется при первом создании).
        - engine_kwargs: дополнительные аргументы, передаваемые в create_async_engine.

        Поведение:
        - Если объект уже инициализирован (_initialized == True), __init__ немедленно возвращает,
          позволяя безопасно вызывать DatabaseManager() многократно.
        - Создаёт AsyncEngine и async_sessionmaker с expire_on_commit=False (рекомендуемая
          настройка для асинхронной работы).
        - Устанавливает _initialized = True по успешному созданию.
        """
        if getattr(self, "_initialized", False):
            return
        if db_url is None:
            raise ValueError("db_url required for initialization")
        self._engine: Optional[AsyncEngine] = create_async_engine(db_url, **engine_kwargs)
        self._session_factory: async_sessionmaker[AsyncSession] = async_sessionmaker(
            self._engine, expire_on_commit=False, class_=AsyncSession
        )
        self._initialized = True

    @property
    def engine(self) -> AsyncEngine:
        """
        Возвращает асинхронный движок (AsyncEngine).
        """
        if self._engine is None:
            raise RuntimeError("Engine not initialized")
        return self._engine

    @property
    def session_factory(self) -> async_sessionmaker[AsyncSession]:
        """
        Возвращает фабрику сессий (async_sessionmaker).
        """
        if self._session_factory is None:
            raise RuntimeError("Session factory not initialized")
        return self._session_factory

    async def dispose(self) -> None:
        """
        Корректно освобождает ресурсы: закрывает движок и очищает внутреннее состояние.

        Поведение:
        - Если движок существует, вызывает await engine.dispose(), затем обнуляет _engine и _session_factory,
        позволяя повторно инициализировать менеджер при необходимости.
        """
        if self._engine is not None:
            await self._engine.dispose()
            self._engine = None
            self._session_factory = None

    async def init_db(self):
        async with self._engine.begin() as c:
            # await c.run_sync(Base.metadata.drop_all)
            await c.run_sync(BaseDB.metadata.create_all)
