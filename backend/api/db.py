from typing import AsyncGenerator

from api.config import settings
from api.students.models import Student  # noqa
from api.scores.models import Subject, Score  # noqa

from contextlib import contextmanager, asynccontextmanager
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy import create_engine, text

from sqlalchemy.ext.asyncio import async_sessionmaker
from sqlalchemy.orm import sessionmaker

from sqlmodel import SQLModel

async_engine = create_async_engine(settings.ASYNC_DB_URL, echo=True)
sync_engine = create_engine(settings.SYNC_DB_URL, echo=True)

async_session_maker = async_sessionmaker(
    async_engine,
    expire_on_commit=False,
)

sync_session_maker = sessionmaker(
    bind=sync_engine,
    expire_on_commit=False,
)

lock_timeout = text("SET lock_timeout = '30s'")


@asynccontextmanager
async def async_session():
    async with async_session_maker() as session:
        try:
            await session.execute(lock_timeout)
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise


@contextmanager
def sync_session():
    with sync_session_maker() as session:
        try:
            session.execute(lock_timeout)
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Get database session"""
    async with async_session() as session:
        yield session


def create_all():
    SQLModel.metadata.create_all(sync_engine)
