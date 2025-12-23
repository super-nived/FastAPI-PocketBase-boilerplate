"""Authentication endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.core.dependencies import get_auth_service
from app.core.responses import success_response
from app.schemas.auth import LoginRequest, RefreshRequest
from app.services.auth_service import AuthService


router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login", status_code=status.HTTP_200_OK)
async def login(
    payload: LoginRequest,
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
) -> dict:
    """Authenticate user."""
    tokens = await auth_service.login(payload.email, payload.password)
    return success_response(
        data=tokens,
        message="Login successful",
    )


@router.post("/refresh", status_code=status.HTTP_200_OK)
async def refresh(
    payload: RefreshRequest,
    auth_service: Annotated[AuthService, Depends(get_auth_service)],
) -> dict:
    """Refresh JWT tokens."""
    tokens = await auth_service.refresh(payload.refresh_token)
    return success_response(
        data=tokens,
        message="Tokens refreshed",
    )

