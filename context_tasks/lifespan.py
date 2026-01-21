import json
from fastapi import FastAPI
from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator
from httpx import AsyncClient, ASGITransport
from log import logger
from models import UserModel
from loader import DB


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    try:
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://testserver") as client:
            check_result = await client.get("/health")
            response = json.loads(check_result.text)
            if check_result.status_code != 200 or not response["db"]:
                fail_message = f"Health check failed: {check_result.status_code} {check_result.text}"
                logger.error(fail_message)
                raise RuntimeError(fail_message)
            else:
                logger.info(f"Health check success: {check_result}: {check_result.text}")
                #TODO: Remove admin creation for production!
                try:
                    # await DB.init_db()
                    await UserModel.create_user(email="aaa@aaa.com", full_name="admin", password="admin", is_superuser=True)
                except Exception as e:
                    logger.error(e)
            yield
    finally:
        logger.info("Shutting down")
        await DB.dispose()
