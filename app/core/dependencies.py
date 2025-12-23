"""FastAPI dependency providers."""

from typing import Annotated, AsyncGenerator

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.config import Settings, get_settings
from app.core.exceptions import UnauthorizedError
from app.core.security import decode_token
from app.repositories.interfaces.user_repository import IUserRepository
from app.repositories.pocketbase.client import PocketBaseClient
from app.repositories.pocketbase.user_repository import PocketBaseUserRepository
from app.services.auth_service import AuthService
from app.services.user_service import UserService


async def get_app_settings() -> Settings:
    """Provide settings instance."""
    return get_settings()


async def get_pocketbase_client(
    settings: Annotated[Settings, Depends(get_app_settings)],
) -> AsyncGenerator[PocketBaseClient, None]:
    """Provide PocketBase client."""
    client = PocketBaseClient(
        base_url=str(settings.pocketbase_url),
        admin_email=settings.pocketbase_admin_email,
        admin_password=settings.pocketbase_admin_password,
    )
    await client.__aenter__()
    try:
        yield client
    finally:
        await client.__aexit__(None, None, None)


async def get_user_repository(
    client: Annotated[PocketBaseClient, Depends(get_pocketbase_client)],
    settings: Annotated[Settings, Depends(get_app_settings)],
) -> IUserRepository:
    """Provide user repository."""
    return PocketBaseUserRepository(client, collection=settings.pocketbase_user_collection)


async def get_user_service(
    repo: Annotated[IUserRepository, Depends(get_user_repository)],
) -> UserService:
    """Provide user service."""
    return UserService(repo)


async def get_auth_service(
    repo: Annotated[IUserRepository, Depends(get_user_repository)],
) -> AuthService:
    """Provide auth service."""
    return AuthService(repo)


security_scheme = HTTPBearer(auto_error=False)


async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security_scheme)],
    user_service: Annotated[UserService, Depends(get_user_service)],
):
    """Resolve current user from bearer token."""
    if not credentials:
        raise UnauthorizedError("Missing credentials")
    payload = decode_token(credentials.credentials)
    user_id = payload.get("sub")
    if not user_id:
        raise UnauthorizedError("Invalid token payload")

    user = await user_service.get_by_id(user_id)
    if not user:
        raise UnauthorizedError("User not found")
    return user
