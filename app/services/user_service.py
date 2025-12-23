"""User service implementation."""

import logging
from typing import Any, Optional

from app.core.exceptions import ConflictError, NotFoundError, ValidationError
from app.core.security import hash_password
from app.repositories.interfaces.user_repository import IUserRepository
from app.services.interfaces.user_service import IUserService


logger = logging.getLogger(__name__)


class UserService(IUserService):
    """Business logic for users."""

    def __init__(self, user_repository: IUserRepository) -> None:
        self._user_repo = user_repository
        self._logger = logging.getLogger(self.__class__.__name__)

    async def get_by_id(self, user_id: str) -> Optional[dict[str, Any]]:
        self._logger.debug("Fetching user by id %s", user_id)
        return await self._user_repo.find_by_id(user_id)

    async def get_by_email(self, email: str) -> Optional[dict[str, Any]]:
        self._logger.debug("Fetching user by email %s", email)
        return await self._user_repo.find_by_email(email)

    async def list_users(self, page: int = 1, page_size: int = 20) -> dict[str, Any]:
        skip = (page - 1) * page_size
        return await self._user_repo.find_all(skip=skip, limit=page_size)

    async def create_user(self, data: dict[str, Any]) -> dict[str, Any]:
        email = data.get("email", "").lower().strip()
        if not email or "@" not in email:
            raise ValidationError("Valid email is required", field="email")

        existing = await self._user_repo.find_by_email(email)
        if existing:
            raise ConflictError(f"User with email '{email}' already exists")

        password = data.get("password")
        if not password:
            raise ValidationError("Password is required", field="password")

        user_data = {
            "email": email,
            "password": hash_password(password),
            "name": data.get("name") or "",
            "is_active": True,
        }

        created = await self._user_repo.create(user_data)
        return created

    async def update_user(self, user_id: str, data: dict[str, Any]) -> Optional[dict[str, Any]]:
        existing = await self._user_repo.find_by_id(user_id)
        if not existing:
            return None

        if "email" in data and data["email"]:
            email = data["email"].lower().strip()
            taken = await self._user_repo.find_by_email(email)
            if taken and taken.get("id") != user_id:
                raise ConflictError(f"Email '{email}' is already taken")
            data["email"] = email

        if "password" in data:
            data["password"] = hash_password(data["password"])

        return await self._user_repo.update(user_id, data)

    async def delete_user(self, user_id: str) -> bool:
        deleted = await self._user_repo.delete(user_id)
        if not deleted:
            raise NotFoundError(resource="User", identifier=user_id)
        return True

