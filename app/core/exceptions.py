"""Custom exception classes."""

from typing import Any, Optional


class APIError(Exception):
    """Base API error."""

    def __init__(self, message: str, code: str = "error", status_code: int = 400):
        self.message = message
        self.code = code
        self.status_code = status_code
        super().__init__(message)


class ValidationError(APIError):
    """Validation error."""

    def __init__(self, message: str, field: Optional[str] = None):
        details: dict[str, Any] = {}
        if field:
            details["field"] = field
        super().__init__(message=message, code="validation_error", status_code=422)
        self.details = details


class NotFoundError(APIError):
    """Resource not found error."""

    def __init__(self, resource: str, identifier: Any):
        super().__init__(
            message=f"{resource} not found",
            code="not_found",
            status_code=404,
        )
        self.details = {"resource": resource, "identifier": identifier}


class ConflictError(APIError):
    """Conflict error."""

    def __init__(self, message: str):
        super().__init__(message=message, code="conflict", status_code=409)


class UnauthorizedError(APIError):
    """Unauthorized access."""

    def __init__(self, message: str = "Unauthorized"):
        super().__init__(message=message, code="unauthorized", status_code=401)


class ForbiddenError(APIError):
    """Forbidden action."""

    def __init__(self, message: str = "Forbidden"):
        super().__init__(message=message, code="forbidden", status_code=403)

