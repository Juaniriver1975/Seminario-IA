from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlmodel import create_engine, Session, SQLModel
from app.core.config import settings

# --- Session Database (SQLite) ---
sqlite_engine = create_engine(
    settings.sqlite_url,
    connect_args={"check_same_thread": False},  # Required for SQLite
)

def init_db():
    """Initialize SQLite database and create tables."""
    SQLModel.metadata.create_all(sqlite_engine)

def get_session_db():
    """Dependency for SQLite session database."""
    with Session(sqlite_engine) as session:
        yield session


# --- Analytical Database (PostgreSQL) ---
postgres_engine = create_async_engine(
    settings.postgres_url,
    echo=settings.debug,
)

AsyncSessionLocal = sessionmaker(
    postgres_engine, 
    class_=AsyncSession, 
    expire_on_commit=False
)

async def get_analytic_db():
    """Dependency for PostgreSQL analytical database."""
    yield postgres_engine
