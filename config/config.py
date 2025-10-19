from typing import Optional

from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic_settings import BaseSettings

# from models.admin import Admin
# from models.student import Student

import models as modelsModule

class Settings(BaseSettings):
    # database configurations
    DATABASE_URL: Optional[str] = None

    # JWT
    secret_key: str = "secret"
    algorithm: str = "HS256"

    class Config:
        env_file = ".env.dev"
        from_attributes  = True


async def initiate_database():
    client = AsyncIOMotorClient(Settings().DATABASE_URL)
    # await init_beanie(
    #     database=client.get_default_database(), document_models=[Admin,Student]
    # )
    
    await init_beanie(
        database=client.get_default_database(), document_models=modelsModule.__allobjects__
    )
