from sqlalchemy.ext.asyncio import AsyncSession


class BaseService:
    """Base service class for all services"""

    def __init__(self, session: AsyncSession):
        """Initialize service with database session"""
        self.session = session
