"""Health check endpoint."""

from fastapi import APIRouter

from app.core.responses import success_response


router = APIRouter(prefix="/health", tags=["Health"])


@router.get("", summary="Health check")
async def health() -> dict:
    """Return service health."""
    return success_response(data={"status": "ok"}, message="Service healthy")

