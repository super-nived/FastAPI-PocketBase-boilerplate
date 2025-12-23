"""FastAPI application entrypoint."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.core.config import get_settings
from app.core.error_handler import register_exception_handlers
from app.core.logging_config import setup_logging


def create_app() -> FastAPI:
    """Create and configure FastAPI application."""
    setup_logging()
    settings = get_settings()
    app = FastAPI(title="FastAPI + PocketBase Boilerplate", version="1.0.0")

    if settings.cors_origins:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=[str(origin) for origin in settings.cors_origins],
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

    app.include_router(api_router, prefix="/api/v1")
    register_exception_handlers(app)
    return app


app = create_app()
