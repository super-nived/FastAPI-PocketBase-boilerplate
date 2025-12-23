"""Authentication service implementation."""

import logging
from typing import Any

from app.core.exceptions import UnauthorizedError
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    verify_password,
)
from app.repositories.interfaces.user_repository import IUserRepository
from app.services.interfaces.auth_service import IAuthService


logger = logging.getLogger(__name__)


class AuthService(IAuthService):
    """Auth related business logic."""

    def __init__(self, user_repository: IUserRepository) -> None:
        self._user_repo = user_repository

    async def login(self, email: str, password: str) -> dict[str, Any]:
        user = await self._user_repo.find_by_email(email.lower().strip())
        if not user or not verify_password(password, user.get("password", "")):
            raise UnauthorizedError("Invalid credentials")

        user_id = user.get("id")
        access = create_access_token(user_id)
        refresh = create_refresh_token(user_id)

        user.pop("password", None)
        return {
            "access_token": access,
            "refresh_token": refresh,
            "user": user,
        }

    async def refresh(self, refresh_token: str) -> dict[str, str]:
        payload = decode_token(refresh_token)
        sub = payload.get("sub")
        if not sub:
            raise UnauthorizedError("Invalid refresh token")

        return {
            "access_token": create_access_token(sub),
            "refresh_token": create_refresh_token(sub),
        }

