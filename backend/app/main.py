from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import init_db, postgres_engine
from app.core.middleware import LoggingMiddleware

from app.routers import sessions as sessions_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize SQLite DB
    init_db()
    yield
    # Shutdown: Close engines
    await postgres_engine.dispose()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    debug=settings.debug,
    lifespan=lifespan,
)

app.add_middleware(LoggingMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(sessions_router.router, prefix="/api/sessions", tags=["sessions"])

# Root endpoint
@app.get("/")
async def root():
    return {"message": f"Welcome to {settings.app_name}"}

@app.get("/health")
def health():
    return {"status": "ok", "version": settings.app_version}
