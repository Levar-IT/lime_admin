import os
import yaml
from pydantic import BaseModel
from log import logger


class DynamicConfig:
    """Динамически создает атрибуты класса на основе ключей словаря при инициализации экземпляра класса"""

    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            if not isinstance(key, str):
                raise TypeError("Keys in the dictionary must be strings")
            if hasattr(self, key):
                raise ValueError(f"Attribute '{key}' already exists")
            setattr(self, key, value)


class AIConfig(BaseModel):
    base_url: str   # AiHub
    api_key: str    # AiHub
    auth_data: str  # GC
    scope: str      # GC


class DatabaseConfig(BaseModel):
    dialect: str = None
    user: str = None
    password: str = None
    host: str = None
    port: str = None
    schema_name: str = None
    connection: str = None


# class RedisConfig(BaseModel):
#     host: str
#     port: int
#     db_id: int


class AppConfigs:
    _instance = None
    aihub_config: AIConfig = None
    # redis_coonfig: RedisConfig = None
    vs_config: DatabaseConfig
    db_api_server: str = None

    path: DynamicConfig = None

    def __new__(cls, config: dict):
        if not cls._instance:
            cls._instance = super(AppConfigs, cls).__new__(cls)
            cls._instance.init(
                raw_config=config
            )
        return cls._instance

    @classmethod
    def init(cls, raw_config):
        try:
            cls.path = DynamicConfig(**raw_config)
            # cls.ai_config = AIConfig(
            #     base_url=cls.path.ai_base_url,   # AiHub
            #     api_key=cls._get_api_key(),         # AiHub
            #     auth_data=cls._get_auth_data(),     # GC
            #     scope = cls.path.gigachat_scope     # GC
            # )
            # cls.redis_config = RedisConfig(
            #     host = cls.path.redis_host,
            #     port = cls.path.redis_port,
            #     db_id = cls.path.redis_db
            # )
            cls.db_config = DatabaseConfig(
                schema_name = cls.path.pg_schema_name,
                connection = os.getenv(cls.path.pg_connection)
            )
        except TypeError as e:
            logger.error(f"TypeError: {e}")
        except ValueError as e:
            logger.error(f"ValueError: {e}")

    @classmethod
    def load_config(cls, path: str):
        with open(path, 'r', encoding='utf-8') as f:
            raw_config = yaml.safe_load(f)
            return raw_config

    @staticmethod
    def _get_secret(secret_path: str) -> str:
        with open(secret_path) as f:
            return f.read().strip()


if __name__ == '__main__':
    c = AppConfigs()
    print(c.st_config.__dict__)
