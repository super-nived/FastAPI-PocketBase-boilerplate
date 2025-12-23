"""User API endpoints."""

import logging
from typing import Annotated

from fastapi import APIRouter, Depends, Query, status

from app.core.dependencies import get_current_user, get_user_service
from app.core.exceptions import NotFoundError
from app.core.responses import paginated_response, success_response
from app.schemas.user import UserCreate, UserResponse, UserUpdate
from app.services.user_service import UserService


logger = logging.getLogger(__name__)
router = APIRouter(prefix="/users", tags=["Users"])


@router.get("", response_model=dict)
async def list_users(
    user_service: Annotated[UserService, Depends(get_user_service)],
    current_user: Annotated[dict, Depends(get_current_user)],
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
) -> dict:
    logger.info("Listing users page %s", page)
    result = await user_service.list_users(page=page, page_size=page_size)
    return paginated_response(
        data=result.get("items", []),
        total=result.get("total", 0),
        page=page,
        page_size=page_size,
        message="Users retrieved",
    )


@router.get("/me", response_model=dict)
async def get_profile(
    current_user: Annotated[dict, Depends(get_current_user)],
) -> dict:
    return success_response(data=current_user, message="Profile retrieved")


@router.get("/{user_id}", response_model=dict)
async def get_user(
    user_id: str,
    user_service: Annotated[UserService, Depends(get_user_service)],
    current_user: Annotated[dict, Depends(get_current_user)],
) -> dict:
    user = await user_service.get_by_id(user_id)
    if not user:
        raise NotFoundError(resource="User", identifier=user_id)
    return success_response(data=user, message="User retrieved")


@router.post("", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    user_service: Annotated[UserService, Depends(get_user_service)],
) -> dict:
    user = await user_service.create_user(user_data.model_dump())
    return success_response(data=user, message="User created")


@router.patch("/{user_id}", response_model=dict)
async def update_user(
    user_id: str,
    user_data: UserUpdate,
    user_service: Annotated[UserService, Depends(get_user_service)],
    current_user: Annotated[dict, Depends(get_current_user)],
) -> dict:
    update_payload = user_data.model_dump(exclude_unset=True)
    user = await user_service.update_user(user_id, update_payload)
    if not user:
        raise NotFoundError(resource="User", identifier=user_id)
    return success_response(data=user, message="User updated")


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: str,
    user_service: Annotated[UserService, Depends(get_user_service)],
    current_user: Annotated[dict, Depends(get_current_user)],
) -> None:
    deleted = await user_service.delete_user(user_id)
    if not deleted:
        raise NotFoundError(resource="User", identifier=user_id)

