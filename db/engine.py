from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from contextlib import asynccontextmanager

from collections.abc import AsyncGenerator

from sqlalchemy.orm import sessionmaker

from db.database import Base

from db.models import User #noqa: F401


engine = create_async_engine('sqlite+aiosqlite:///pelment.db', echo=True)
async_session_maker = sessionmaker(
    engine, expire_on_commit=False, class_=AsyncSession
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

@asynccontextmanager
async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session_maker() as session:
        yield session

async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)