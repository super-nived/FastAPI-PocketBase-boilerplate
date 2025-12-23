"""Global exception handlers."""

import logging
from typing import Any

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core import responses
from app.core.exceptions import APIError


logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI) -> None:
    """Register custom exception handlers."""

    @app.exception_handler(APIError)
    async def handle_api_error(request: Request, exc: APIError) -> JSONResponse:
        logger.error(f"API error: {exc.message}", extra={"path": request.url.path})
        payload = responses.error_response(
            code=exc.code,
            message=exc.message,
            details=getattr(exc, "details", None),
            status_code=exc.status_code,
        )
        return JSONResponse(status_code=exc.status_code, content=payload)

    @app.exception_handler(Exception)
    async def handle_unexpected_error(request: Request, exc: Exception) -> JSONResponse:
        logger.exception("Unhandled error", exc_info=exc)
        payload = responses.error_response(
            code="internal_error",
            message="Internal server error",
            status_code=500,
        )
        return JSONResponse(status_code=500, content=payload)

