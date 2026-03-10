from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.pool import NullPool
import os

# MySQL Database configuration
# Get DATABASE_URL from environment variable or use default
# For production, always use environment variables!
# Password with @ symbol needs to be URL-encoded: @ becomes %40
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+aiomysql://root:YOUR_PASSWORD@localhost/incident_management"
)

# SQL logs can be noisy; enable only when needed.
SQL_ECHO = os.getenv("SQL_ECHO", "false").lower() == "true"

# Create async engine
engine = create_async_engine(
    DATABASE_URL,
    echo=SQL_ECHO,
    poolclass=NullPool,
)

# Create async session maker
AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
)

Base = declarative_base()


# Dependency to get database session
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
