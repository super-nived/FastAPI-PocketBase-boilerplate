"""Standard API responses."""

from math import ceil
from typing import Any, Iterable, Optional


def success_response(data: Any, message: str = "Success", meta: Optional[dict] = None) -> dict:
    """Return standard success response."""
    return {
        "success": True,
        "message": message,
        "data": data,
        "meta": meta,
    }


def paginated_response(
    data: Iterable[Any],
    total: int,
    page: int,
    page_size: int,
    message: str = "Success",
) -> dict:
    """Return paginated response."""
    total_pages = ceil(total / page_size) if page_size else 0
    meta = {
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages,
        "has_next": page < total_pages,
        "has_prev": page > 1,
    }
    return success_response(data=list(data), message=message, meta=meta)


def error_response(code: str, message: str, details: Any = None, status_code: int = 400) -> dict:
    """Return error response payload."""
    return {
        "success": False,
        "error": {
            "code": code,
            "message": message,
            "details": details,
        },
        "status_code": status_code,
    }

