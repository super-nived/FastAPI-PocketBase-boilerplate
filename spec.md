# FastAPI + PocketBase Boilerplate

## Production-Ready, SOLID-Based, Scalable Architecture

---

## Table of Contents

1. [Overview](#1-overview)
2. [Architecture Principles](#2-architecture-principles)
3. [Folder Structure](#3-folder-structure)
4. [Detailed Module Specifications](#4-detailed-module-specifications)
5. [Code Templates](#5-code-templates)
6. [Database Patterns](#6-database-patterns)
7. [External API Integration](#7-external-api-integration)
8. [Configuration](#8-configuration)
9. [Testing](#9-testing)
10. [Quick Start](#10-quick-start)

---

## 1. Overview

### 1.1 What This Boilerplate Provides

| Feature | Description |
|---------|-------------|
| **Clean Architecture** | Separation of concerns with clear layer boundaries |
| **SOLID Principles** | Single responsibility, Open/closed, Dependency inversion |
| **Plugin System** | Add new features without modifying existing code |
| **Repository Pattern** | Database-agnostic data access layer |
| **External API Integration** | Resilient external service connections |
| **Error Handling** | Centralized, consistent error responses |
| **Logging** | Structured logging throughout |
| **Dependency Injection** | Loose coupling, easy testing |
| **Type Safety** | Full type hints with Pydantic validation |

### 1.2 Tech Stack

| Component | Technology |
|-----------|------------|
| Framework | FastAPI |
| Database | PocketBase |
| Validation | Pydantic v2 |
| HTTP Client | httpx |
| Auth | JWT (python-jose) |
| Python | 3.11+ |

---

## 2. Architecture Principles

### 2.1 SOLID Principles Applied

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           SOLID IN THIS BOILERPLATE                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  S - Single Responsibility                                                   │
│      • Each file/class has ONE job                                          │
│      • Services handle business logic ONLY                                  │
│      • Repositories handle data access ONLY                                 │
│      • Routes handle HTTP ONLY                                              │
│                                                                              │
│  O - Open/Closed                                                            │
│      • Add new features via NEW files, not modifying existing               │
│      • Plugin/Registry pattern for extensibility                            │
│      • Base classes for extension                                           │
│                                                                              │
│  L - Liskov Substitution                                                    │
│      • All implementations can replace their interfaces                     │
│      • Repository implementations are swappable                             │
│                                                                              │
│  I - Interface Segregation                                                  │
│      • Small, focused interfaces                                            │
│      • Clients don't depend on methods they don't use                       │
│                                                                              │
│  D - Dependency Inversion                                                   │
│      • High-level modules depend on abstractions                            │
│      • Services depend on repository INTERFACES                             │
│      • Dependency injection via FastAPI Depends                             │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 2.2 Layer Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              API LAYER                                       │
│                    • Receives HTTP requests                                  │
│                    • Validates input (Pydantic)                              │
│                    • Returns responses                                       │
│                    • NO business logic                                       │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                           SERVICE LAYER                                      │
│                    • Business logic                                          │
│                    • Orchestrates operations                                 │
│                    • Depends on repository INTERFACES                        │
│                    • NO database knowledge                                   │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    ▼                               ▼
┌───────────────────────────────────┐ ┌───────────────────────────────────────┐
│        REPOSITORY LAYER           │ │         INTEGRATION LAYER             │
│  • Data access abstraction        │ │  • External API connections           │
│  • PocketBase implementation      │ │  • Resilience patterns                │
│  • Can swap to PostgreSQL/etc     │ │  • Data adapters                      │
└───────────────────────────────────┘ └───────────────────────────────────────┘
                    │                               │
                    ▼                               ▼
┌───────────────────────────────────┐ ┌───────────────────────────────────────┐
│           PocketBase              │ │         External APIs                 │
└───────────────────────────────────┘ └───────────────────────────────────────┘
```

---

## 3. Folder Structure

```
app/
│
├── main.py                              # Application entry point
├── __init__.py
│
│   ════════════════════════════════════════════════════════════════════════
│   CORE - Framework utilities (used everywhere)
│   ════════════════════════════════════════════════════════════════════════
│
├── core/
│   ├── __init__.py
│   ├── config.py                        # Environment settings (Pydantic)
│   ├── security.py                      # JWT, password hashing
│   ├── exceptions.py                    # Custom exception classes
│   ├── error_handler.py                 # Global exception handlers
│   ├── responses.py                     # Standard response format
│   ├── logging_config.py                # Logging setup
│   └── dependencies.py                  # FastAPI dependency factories
│
│   ════════════════════════════════════════════════════════════════════════
│   API - HTTP layer (thin controllers)
│   ════════════════════════════════════════════════════════════════════════
│
├── api/
│   ├── __init__.py
│   └── v1/
│       ├── __init__.py
│       ├── router.py                    # Aggregates all v1 routes
│       ├── health.py                    # Health check endpoint
│       ├── auth.py                      # Authentication endpoints
│       └── users.py                     # Example resource endpoints
│
│   ════════════════════════════════════════════════════════════════════════
│   SERVICES - Business logic layer
│   ════════════════════════════════════════════════════════════════════════
│
├── services/
│   ├── __init__.py
│   ├── interfaces/                      # Service contracts
│   │   ├── __init__.py
│   │   ├── base_service.py              # IBaseService
│   │   ├── auth_service.py              # IAuthService
│   │   └── user_service.py              # IUserService
│   ├── auth_service.py                  # Authentication implementation
│   └── user_service.py                  # User service implementation
│
│   ════════════════════════════════════════════════════════════════════════
│   REPOSITORIES - Data access layer
│   ════════════════════════════════════════════════════════════════════════
│
├── repositories/
│   ├── __init__.py
│   ├── interfaces/                      # Repository contracts
│   │   ├── __init__.py
│   │   ├── base_repository.py           # IBaseRepository (generic CRUD)
│   │   └── user_repository.py           # IUserRepository
│   └── pocketbase/                      # PocketBase implementation
│       ├── __init__.py
│       ├── client.py                    # PocketBase HTTP client
│       ├── base_repository.py           # Generic CRUD implementation
│       └── user_repository.py           # User repository implementation
│
│   ════════════════════════════════════════════════════════════════════════
│   INTEGRATIONS - External API connections
│   ════════════════════════════════════════════════════════════════════════
│
├── integrations/
│   ├── __init__.py
│   ├── base/                            # Base integration utilities
│   │   ├── __init__.py
│   │   ├── client_interface.py          # IExternalClient
│   │   ├── base_client.py               # HTTP client with resilience
│   │   ├── circuit_breaker.py           # Circuit breaker pattern
│   │   ├── retry_handler.py             # Retry with backoff
│   │   └── rate_limiter.py              # Request throttling
│   ├── registry.py                      # Integration registry
│   └── clients/                         # External API clients
│       └── _template/                   # Template for new integrations
│           ├── __init__.py
│           ├── client.py
│           ├── adapter.py
│           └── schemas.py
│
│   ════════════════════════════════════════════════════════════════════════
│   SCHEMAS - Pydantic models
│   ════════════════════════════════════════════════════════════════════════
│
├── schemas/
│   ├── __init__.py
│   ├── common.py                        # Shared schemas (pagination, etc.)
│   ├── auth.py                          # Auth request/response schemas
│   └── user.py                          # User schemas
│
│   ════════════════════════════════════════════════════════════════════════
│   MODELS - Domain entities (optional)
│   ════════════════════════════════════════════════════════════════════════
│
├── models/
│   ├── __init__.py
│   └── user.py                          # User domain model
│
│   ════════════════════════════════════════════════════════════════════════
│   UTILS - Helper utilities
│   ════════════════════════════════════════════════════════════════════════
│
├── utils/
│   ├── __init__.py
│   ├── date_utils.py                    # Date/time helpers
│   └── string_utils.py                  # String manipulation
│
│   ════════════════════════════════════════════════════════════════════════
│   TESTS
│   ════════════════════════════════════════════════════════════════════════
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py                      # Pytest fixtures
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── services/
│   │   └── repositories/
│   └── integration/
│       ├── __init__.py
│       └── api/
│
│   ════════════════════════════════════════════════════════════════════════
│   ROOT FILES
│   ════════════════════════════════════════════════════════════════════════
│
├── .env.example
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## 4. Detailed Module Specifications

### 4.1 `core/` - Framework Utilities

| File | Purpose | Used By |
|------|---------|---------|
| `config.py` | Load environment variables with validation | Entire app |
| `security.py` | JWT creation/verification, password hashing | Auth service, routes |
| `exceptions.py` | Custom exception classes with error codes | All layers |
| `error_handler.py` | Global exception handlers for FastAPI | main.py |
| `responses.py` | Standard API response format | API routes |
| `logging_config.py` | Structured logging setup | Entire app |
| `dependencies.py` | FastAPI Depends() factories | API routes |

### 4.2 `api/` - HTTP Layer

| File | Purpose | Key Rule |
|------|---------|----------|
| `router.py` | Combines all routes | Import and include only |
| `health.py` | Health check endpoint | No dependencies |
| `auth.py` | Login, register, refresh | Calls AuthService |
| `users.py` | User CRUD endpoints | Calls UserService |

**Key Rule:** Routes are THIN - no business logic, only:
1. Receive request
2. Call service
3. Return response

### 4.3 `services/` - Business Logic

| File | Purpose | Depends On |
|------|---------|------------|
| `interfaces/base_service.py` | Base service contract | Nothing |
| `interfaces/auth_service.py` | Auth service contract | Nothing |
| `interfaces/user_service.py` | User service contract | Nothing |
| `auth_service.py` | Login, register logic | IUserRepository |
| `user_service.py` | User CRUD logic | IUserRepository |

**Key Rule:** Services depend on INTERFACES, not concrete implementations.

### 4.4 `repositories/` - Data Access

| File | Purpose | Implements |
|------|---------|------------|
| `interfaces/base_repository.py` | Generic CRUD contract | - |
| `interfaces/user_repository.py` | User-specific queries | IBaseRepository |
| `pocketbase/client.py` | PocketBase HTTP client | - |
| `pocketbase/base_repository.py` | Generic CRUD for PocketBase | IBaseRepository |
| `pocketbase/user_repository.py` | User queries for PocketBase | IUserRepository |

**Key Rule:** Can swap PocketBase for PostgreSQL by creating `postgresql/` folder with same interfaces.

### 4.5 `integrations/` - External APIs

| File | Purpose |
|------|---------|
| `base/client_interface.py` | External client contract |
| `base/base_client.py` | HTTP client with retry, circuit breaker |
| `base/circuit_breaker.py` | Prevent cascade failures |
| `base/retry_handler.py` | Exponential backoff retry |
| `base/rate_limiter.py` | Request throttling |
| `registry.py` | Register/retrieve external clients |

### 4.6 `schemas/` - Pydantic Models

| File | Purpose |
|------|---------|
| `common.py` | Pagination, sorting, base response |
| `auth.py` | LoginRequest, TokenResponse |
| `user.py` | UserCreate, UserUpdate, UserResponse |

---

## 5. Code Templates

### 5.1 `main.py`

```python
"""
FastAPI Application Entry Point.

Creates and configures the FastAPI application.
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_v1_router
from app.core.config import get_settings
from app.core.error_handler import register_exception_handlers
from app.core.logging_config import setup_logging


logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan manager.
    
    Startup:
        - Configure logging
        - Initialize database connections
        - Start background tasks
        
    Shutdown:
        - Close database connections
        - Cleanup resources
    """
    # ===== STARTUP =====
    setup_logging()
    logger.info("Starting application...")
    
    # Initialize any startup tasks here
    
    logger.info("Application started successfully")
    
    yield
    
    # ===== SHUTDOWN =====
    logger.info("Shutting down application...")
    
    # Cleanup tasks here
    
    logger.info("Application shutdown complete")


def create_application() -> FastAPI:
    """
    Application factory.
    
    Creates FastAPI app with:
    - CORS middleware
    - Exception handlers
    - API routers
    
    Returns:
        Configured FastAPI application.
    """
    settings = get_settings()
    
    app = FastAPI(
        title=settings.app_name,
        description="FastAPI + PocketBase Boilerplate",
        version="1.0.0",
        docs_url="/api/docs" if settings.debug else None,
        redoc_url="/api/redoc" if settings.debug else None,
        openapi_url="/api/openapi.json" if settings.debug else None,
        lifespan=lifespan,
    )
    
    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Exception handlers
    register_exception_handlers(app)
    
    # Routers
    app.include_router(api_v1_router, prefix="/api/v1")
    
    return app


app = create_application()
```

---

### 5.2 `core/config.py`

```python
"""
Application Configuration.

Loads and validates environment variables using Pydantic Settings.
"""

from functools import lru_cache
from typing import List

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    
    Attributes:
        app_name: Application name for logging.
        app_env: Environment (development/staging/production).
        debug: Enable debug mode.
        
        pocketbase_url: PocketBase server URL.
        pocketbase_admin_email: Admin email for authentication.
        pocketbase_admin_password: Admin password.
        
        jwt_secret_key: Secret key for JWT signing.
        jwt_algorithm: JWT algorithm.
        jwt_access_token_expire_minutes: Access token expiration.
        jwt_refresh_token_expire_days: Refresh token expiration.
        
        cors_origins: Allowed CORS origins.
        log_level: Logging level.
    """
    
    # Application
    app_name: str = Field(default="FastAPI Boilerplate")
    app_env: str = Field(default="development")
    debug: bool = Field(default=False)
    
    # PocketBase
    pocketbase_url: str = Field(default="http://localhost:8090")
    pocketbase_admin_email: str = Field(...)
    pocketbase_admin_password: str = Field(...)
    
    # JWT
    jwt_secret_key: str = Field(...)
    jwt_algorithm: str = Field(default="HS256")
    jwt_access_token_expire_minutes: int = Field(default=30)
    jwt_refresh_token_expire_days: int = Field(default=7)
    
    # CORS
    cors_origins: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:8080"]
    )
    
    # Logging
    log_level: str = Field(default="INFO")
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )
    
    @field_validator("app_env")
    @classmethod
    def validate_app_env(cls, v: str) -> str:
        """Validate environment value."""
        allowed = ["development", "staging", "production", "testing"]
        if v.lower() not in allowed:
            raise ValueError(f"app_env must be one of: {allowed}")
        return v.lower()
    
    @field_validator("log_level")
    @classmethod
    def validate_log_level(cls, v: str) -> str:
        """Validate log level."""
        allowed = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if v.upper() not in allowed:
            raise ValueError(f"log_level must be one of: {allowed}")
        return v.upper()
    
    @property
    def is_production(self) -> bool:
        """Check if running in production."""
        return self.app_env == "production"
    
    @property
    def is_development(self) -> bool:
        """Check if running in development."""
        return self.app_env == "development"


@lru_cache
def get_settings() -> Settings:
    """
    Get cached settings instance.
    
    Uses LRU cache to load settings only once.
    
    Returns:
        Settings instance.
    """
    return Settings()
```

---

### 5.3 `core/exceptions.py`

```python
"""
Custom Exception Classes.

All application exceptions inherit from ApplicationError.
This ensures consistent error handling and response format.
"""

from typing import Any, Optional


class ApplicationError(Exception):
    """
    Base exception for all application errors.
    
    Attributes:
        message: Human-readable error message.
        code: Machine-readable error code.
        details: Additional error context.
        status_code: HTTP status code.
    """
    
    def __init__(
        self,
        message: str,
        code: str = "APPLICATION_ERROR",
        details: Optional[Any] = None,
        status_code: int = 500,
    ) -> None:
        self.message = message
        self.code = code
        self.details = details
        self.status_code = status_code
        super().__init__(self.message)
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for API response."""
        return {
            "code": self.code,
            "message": self.message,
            "details": self.details,
        }


class NotFoundError(ApplicationError):
    """Resource not found (404)."""
    
    def __init__(
        self,
        resource: str,
        identifier: str,
        details: Optional[Any] = None,
    ) -> None:
        super().__init__(
            message=f"{resource} with identifier '{identifier}' not found",
            code="RESOURCE_NOT_FOUND",
            details={"resource": resource, "identifier": identifier, **(details or {})},
            status_code=404,
        )


class ValidationError(ApplicationError):
    """Data validation failed (422)."""
    
    def __init__(
        self,
        message: str,
        field: Optional[str] = None,
        details: Optional[Any] = None,
    ) -> None:
        super().__init__(
            message=message,
            code="VALIDATION_ERROR",
            details={"field": field, **(details or {})},
            status_code=422,
        )


class UnauthorizedError(ApplicationError):
    """Authentication required (401)."""
    
    def __init__(
        self,
        message: str = "Authentication required",
        details: Optional[Any] = None,
    ) -> None:
        super().__init__(
            message=message,
            code="UNAUTHORIZED",
            details=details,
            status_code=401,
        )


class ForbiddenError(ApplicationError):
    """Permission denied (403)."""
    
    def __init__(
        self,
        message: str = "Permission denied",
        details: Optional[Any] = None,
    ) -> None:
        super().__init__(
            message=message,
            code="FORBIDDEN",
            details=details,
            status_code=403,
        )


class ConflictError(ApplicationError):
    """Resource conflict (409)."""
    
    def __init__(
        self,
        message: str,
        details: Optional[Any] = None,
    ) -> None:
        super().__init__(
            message=message,
            code="CONFLICT",
            details=details,
            status_code=409,
        )


class DatabaseError(ApplicationError):
    """Database operation failed (502)."""
    
    def __init__(
        self,
        message: str,
        operation: str,
        details: Optional[Any] = None,
    ) -> None:
        super().__init__(
            message=f"Database error during {operation}: {message}",
            code="DATABASE_ERROR",
            details={"operation": operation, **(details or {})},
            status_code=502,
        )


class ExternalServiceError(ApplicationError):
    """External API call failed (502)."""
    
    def __init__(
        self,
        service: str,
        message: str,
        operation: str,
        details: Optional[Any] = None,
    ) -> None:
        super().__init__(
            message=f"[{service}] {message}",
            code=f"{service.upper()}_ERROR",
            details={"service": service, "operation": operation, **(details or {})},
            status_code=502,
        )
```

---

### 5.4 `core/error_handler.py`

```python
"""
Global Exception Handlers.

Registers exception handlers for FastAPI application.
Ensures all errors return consistent response format.
"""

import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import ValidationError as PydanticValidationError

from app.core.exceptions import ApplicationError
from app.core.responses import error_response


logger = logging.getLogger(__name__)


def register_exception_handlers(app: FastAPI) -> None:
    """
    Register all exception handlers.
    
    Args:
        app: FastAPI application instance.
    """
    
    @app.exception_handler(ApplicationError)
    async def application_error_handler(
        request: Request,
        exc: ApplicationError,
    ) -> JSONResponse:
        """Handle custom application errors."""
        logger.error(
            f"Application error: {exc.code} - {exc.message}",
            extra={"details": exc.details, "path": request.url.path},
        )
        
        return JSONResponse(
            status_code=exc.status_code,
            content=error_response(
                message=exc.message,
                code=exc.code,
                details=exc.details,
            ),
        )
    
    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(
        request: Request,
        exc: RequestValidationError,
    ) -> JSONResponse:
        """Handle Pydantic validation errors."""
        errors = []
        for error in exc.errors():
            errors.append({
                "field": ".".join(str(loc) for loc in error["loc"]),
                "message": error["msg"],
                "type": error["type"],
            })
        
        logger.warning(
            f"Validation error on {request.url.path}",
            extra={"errors": errors},
        )
        
        return JSONResponse(
            status_code=422,
            content=error_response(
                message="Validation failed",
                code="VALIDATION_ERROR",
                details=errors,
            ),
        )
    
    @app.exception_handler(Exception)
    async def generic_error_handler(
        request: Request,
        exc: Exception,
    ) -> JSONResponse:
        """Handle unexpected errors."""
        logger.exception(
            f"Unexpected error on {request.url.path}: {exc}",
            exc_info=True,
        )
        
        return JSONResponse(
            status_code=500,
            content=error_response(
                message="An unexpected error occurred",
                code="INTERNAL_SERVER_ERROR",
                details=None,
            ),
        )
```

---

### 5.5 `core/responses.py`

```python
"""
Standardized API Response Module.

All API responses follow consistent structure.
"""

from typing import Any, Optional


def success_response(
    data: Any,
    message: str = "Success",
    meta: Optional[dict[str, Any]] = None,
) -> dict[str, Any]:
    """
    Create success response.
    
    Args:
        data: Response payload.
        message: Success message.
        meta: Optional metadata (pagination, etc.).
    
    Returns:
        Formatted response dictionary.
    
    Example:
        {
            "success": true,
            "message": "User created successfully",
            "data": {"id": "123", "email": "user@example.com"},
            "meta": null
        }
    """
    return {
        "success": True,
        "message": message,
        "data": data,
        "meta": meta,
    }


def error_response(
    message: str,
    code: str = "ERROR",
    details: Optional[Any] = None,
) -> dict[str, Any]:
    """
    Create error response.
    
    Args:
        message: Error message.
        code: Error code.
        details: Additional error details.
    
    Returns:
        Formatted error dictionary.
    
    Example:
        {
            "success": false,
            "error": {
                "code": "NOT_FOUND",
                "message": "User not found",
                "details": {"id": "123"}
            }
        }
    """
    return {
        "success": False,
        "error": {
            "code": code,
            "message": message,
            "details": details,
        },
    }


def paginated_response(
    data: list[Any],
    total: int,
    page: int,
    page_size: int,
    message: str = "Success",
) -> dict[str, Any]:
    """
    Create paginated response.
    
    Args:
        data: Items for current page.
        total: Total item count.
        page: Current page (1-indexed).
        page_size: Items per page.
        message: Success message.
    
    Returns:
        Formatted paginated response.
    
    Example:
        {
            "success": true,
            "message": "Success",
            "data": [...],
            "meta": {
                "pagination": {
                    "total": 100,
                    "page": 1,
                    "page_size": 20,
                    "total_pages": 5,
                    "has_next": true,
                    "has_prev": false
                }
            }
        }
    """
    total_pages = (total + page_size - 1) // page_size if page_size > 0 else 0
    
    return {
        "success": True,
        "message": message,
        "data": data,
        "meta": {
            "pagination": {
                "total": total,
                "page": page,
                "page_size": page_size,
                "total_pages": total_pages,
                "has_next": page < total_pages,
                "has_prev": page > 1,
            },
        },
    }
```

---

### 5.6 `core/security.py`

```python
"""
Security Module.

JWT token handling and password hashing.
"""

import logging
from datetime import datetime, timedelta, timezone
from typing import Any, Optional

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import get_settings


logger = logging.getLogger(__name__)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt.
    
    Args:
        password: Plain text password.
    
    Returns:
        Hashed password.
    """
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password against hash.
    
    Args:
        plain_password: Plain text password.
        hashed_password: Hashed password.
    
    Returns:
        True if password matches.
    """
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(
    data: dict[str, Any],
    expires_delta: Optional[timedelta] = None,
) -> str:
    """
    Create JWT access token.
    
    Args:
        data: Token payload data.
        expires_delta: Custom expiration time.
    
    Returns:
        Encoded JWT token.
    """
    settings = get_settings()
    
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.jwt_access_token_expire_minutes
        )
    
    to_encode.update({
        "exp": expire,
        "type": "access",
    })
    
    return jwt.encode(
        to_encode,
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )


def create_refresh_token(
    data: dict[str, Any],
    expires_delta: Optional[timedelta] = None,
) -> str:
    """
    Create JWT refresh token.
    
    Args:
        data: Token payload data.
        expires_delta: Custom expiration time.
    
    Returns:
        Encoded JWT token.
    """
    settings = get_settings()
    
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            days=settings.jwt_refresh_token_expire_days
        )
    
    to_encode.update({
        "exp": expire,
        "type": "refresh",
    })
    
    return jwt.encode(
        to_encode,
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm,
    )


def verify_token(token: str, token_type: str = "access") -> Optional[dict[str, Any]]:
    """
    Verify and decode JWT token.
    
    Args:
        token: JWT token string.
        token_type: Expected token type (access/refresh).
    
    Returns:
        Token payload if valid, None otherwise.
    """
    settings = get_settings()
    
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms=[settings.jwt_algorithm],
        )
        
        # Verify token type
        if payload.get("type") != token_type:
            logger.warning(f"Invalid token type: expected {token_type}")
            return None
        
        return payload
        
    except JWTError as e:
        logger.warning(f"Token verification failed: {e}")
        return None
```

---

### 5.7 `core/dependencies.py`

```python
"""
FastAPI Dependency Injection Module.

Provides reusable dependencies for route handlers.
"""

import logging
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.config import Settings, get_settings
from app.core.security import verify_token
from app.repositories.pocketbase.client import PocketBaseClient
from app.repositories.pocketbase.user_repository import PocketBaseUserRepository
from app.services.user_service import UserService
from app.services.auth_service import AuthService


logger = logging.getLogger(__name__)
security = HTTPBearer()


# =============================================================================
# Database Dependencies
# =============================================================================

async def get_pocketbase_client(
    settings: Annotated[Settings, Depends(get_settings)],
) -> PocketBaseClient:
    """
    Create PocketBase client.
    
    Yields:
        Authenticated PocketBase client.
    """
    client = PocketBaseClient(
        base_url=settings.pocketbase_url,
        admin_email=settings.pocketbase_admin_email,
        admin_password=settings.pocketbase_admin_password,
    )
    try:
        await client.authenticate()
        yield client
    finally:
        await client.close()


# =============================================================================
# Repository Dependencies
# =============================================================================

async def get_user_repository(
    client: Annotated[PocketBaseClient, Depends(get_pocketbase_client)],
) -> PocketBaseUserRepository:
    """
    Create user repository.
    
    Returns:
        User repository instance.
    """
    return PocketBaseUserRepository(client)


# =============================================================================
# Service Dependencies
# =============================================================================

async def get_user_service(
    user_repo: Annotated[PocketBaseUserRepository, Depends(get_user_repository)],
) -> UserService:
    """
    Create user service.
    
    Returns:
        User service instance.
    """
    return UserService(user_repository=user_repo)


async def get_auth_service(
    user_repo: Annotated[PocketBaseUserRepository, Depends(get_user_repository)],
) -> AuthService:
    """
    Create auth service.
    
    Returns:
        Auth service instance.
    """
    return AuthService(user_repository=user_repo)


# =============================================================================
# Authentication Dependencies
# =============================================================================

async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)],
    user_service: Annotated[UserService, Depends(get_user_service)],
) -> dict:
    """
    Get current authenticated user.
    
    Args:
        credentials: Bearer token from request.
        user_service: User service for fetching user.
    
    Returns:
        Current user data.
    
    Raises:
        HTTPException: If token invalid or user not found.
    """
    payload = verify_token(credentials.credentials, token_type="access")
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload",
        )
    
    user = await user_service.get_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )
    
    return user


async def get_current_user_optional(
    credentials: Annotated[
        HTTPAuthorizationCredentials | None,
        Depends(HTTPBearer(auto_error=False)),
    ],
    user_service: Annotated[UserService, Depends(get_user_service)],
) -> dict | None:
    """
    Get current user if authenticated, None otherwise.
    
    Use for endpoints that work with or without authentication.
    """
    if credentials is None:
        return None
    
    payload = verify_token(credentials.credentials, token_type="access")
    if payload is None:
        return None
    
    user_id = payload.get("sub")
    if not user_id:
        return None
    
    return await user_service.get_by_id(user_id)
```

---

### 5.8 `core/logging_config.py`

```python
"""
Logging Configuration Module.

Sets up structured logging for the application.
"""

import logging
import sys
from typing import Any

from app.core.config import get_settings


class ColoredFormatter(logging.Formatter):
    """
    Colored log formatter for console output.
    
    Colors:
    - DEBUG: Cyan
    - INFO: Green
    - WARNING: Yellow
    - ERROR: Red
    - CRITICAL: Bold Red
    """
    
    COLORS = {
        "DEBUG": "\033[36m",     # Cyan
        "INFO": "\033[32m",      # Green
        "WARNING": "\033[33m",   # Yellow
        "ERROR": "\033[31m",     # Red
        "CRITICAL": "\033[1;31m", # Bold Red
    }
    RESET = "\033[0m"
    
    def format(self, record: logging.LogRecord) -> str:
        """Format log record with colors."""
        color = self.COLORS.get(record.levelname, self.RESET)
        record.levelname = f"{color}{record.levelname}{self.RESET}"
        return super().format(record)


def setup_logging() -> None:
    """
    Configure application logging.
    
    Sets up:
    - Console handler with colored output
    - Log level from settings
    - Structured format with timestamp, level, module, message
    """
    settings = get_settings()
    
    # Root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(settings.log_level)
    
    # Clear existing handlers
    root_logger.handlers.clear()
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(settings.log_level)
    
    # Format
    if settings.is_development:
        formatter = ColoredFormatter(
            fmt="%(asctime)s | %(levelname)-8s | %(name)s:%(lineno)d | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    else:
        # JSON format for production (can be parsed by log aggregators)
        formatter = logging.Formatter(
            fmt='{"timestamp": "%(asctime)s", "level": "%(levelname)s", '
                '"logger": "%(name)s", "message": "%(message)s"}',
            datefmt="%Y-%m-%dT%H:%M:%S%z",
        )
    
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)
    
    # Reduce noise from third-party libraries
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
```

---

### 5.9 Repository Interface

**File:** `app/repositories/interfaces/base_repository.py`

```python
"""
Base Repository Interface.

Defines generic CRUD contract for all repositories.
"""

from abc import ABC, abstractmethod
from typing import Any, Generic, Optional, TypeVar


T = TypeVar("T")


class IBaseRepository(ABC, Generic[T]):
    """
    Abstract base repository with generic CRUD operations.
    
    Type Parameters:
        T: Entity type this repository manages.
    
    All repositories should extend this interface.
    """
    
    @abstractmethod
    async def find_by_id(self, id: str) -> Optional[T]:
        """
        Find entity by ID.
        
        Args:
            id: Entity identifier.
        
        Returns:
            Entity if found, None otherwise.
        """
        pass
    
    @abstractmethod
    async def find_all(
        self,
        skip: int = 0,
        limit: int = 20,
        filters: Optional[dict[str, Any]] = None,
        sort: Optional[str] = None,
    ) -> dict[str, Any]:
        """
        Find all entities with pagination.
        
        Args:
            skip: Number of records to skip.
            limit: Maximum records to return.
            filters: Optional filter conditions.
            sort: Sort expression.
        
        Returns:
            Dict with 'items' and 'total'.
        """
        pass
    
    @abstractmethod
    async def create(self, data: dict[str, Any]) -> T:
        """
        Create new entity.
        
        Args:
            data: Entity data.
        
        Returns:
            Created entity with ID.
        """
        pass
    
    @abstractmethod
    async def update(self, id: str, data: dict[str, Any]) -> Optional[T]:
        """
        Update existing entity.
        
        Args:
            id: Entity identifier.
            data: Updated data.
        
        Returns:
            Updated entity if found.
        """
        pass
    
    @abstractmethod
    async def delete(self, id: str) -> bool:
        """
        Delete entity.
        
        Args:
            id: Entity identifier.
        
        Returns:
            True if deleted, False if not found.
        """
        pass
    
    @abstractmethod
    async def exists(self, id: str) -> bool:
        """
        Check if entity exists.
        
        Args:
            id: Entity identifier.
        
        Returns:
            True if exists.
        """
        pass
```

---

### 5.10 PocketBase Client

**File:** `app/repositories/pocketbase/client.py`

```python
"""
PocketBase Client Module.

HTTP client for PocketBase database operations.
"""

import logging
from typing import Any, Optional

import httpx

from app.core.exceptions import DatabaseError


logger = logging.getLogger(__name__)


class PocketBaseClient:
    """
    HTTP client for PocketBase.
    
    Handles:
    - Admin authentication
    - Collection operations
    - Request/response formatting
    - Error handling
    
    Usage:
        client = PocketBaseClient(url, email, password)
        await client.authenticate()
        records = await client.get_records("users")
        await client.close()
    """
    
    def __init__(
        self,
        base_url: str,
        admin_email: str,
        admin_password: str,
        timeout: int = 30,
    ) -> None:
        """
        Initialize PocketBase client.
        
        Args:
            base_url: PocketBase server URL.
            admin_email: Admin email for auth.
            admin_password: Admin password.
            timeout: Request timeout in seconds.
        """
        self._base_url = base_url.rstrip("/")
        self._admin_email = admin_email
        self._admin_password = admin_password
        self._timeout = timeout
        
        self._client: Optional[httpx.AsyncClient] = None
        self._token: Optional[str] = None
        self._logger = logging.getLogger(__name__)
    
    async def authenticate(self) -> None:
        """
        Authenticate with PocketBase as admin.
        
        Gets admin token for subsequent API calls.
        
        Raises:
            DatabaseError: If authentication fails.
        """
        self._logger.info("Authenticating with PocketBase...")
        
        self._client = httpx.AsyncClient(
            base_url=self._base_url,
            timeout=self._timeout,
        )
        
        try:
            response = await self._client.post(
                "/api/admins/auth-with-password",
                json={
                    "identity": self._admin_email,
                    "password": self._admin_password,
                },
            )
            response.raise_for_status()
            
            data = response.json()
            self._token = data.get("token")
            
            # Set auth header for all future requests
            self._client.headers["Authorization"] = self._token
            
            self._logger.info("PocketBase authentication successful")
            
        except httpx.HTTPStatusError as e:
            self._logger.error(f"Authentication failed: {e.response.status_code}")
            raise DatabaseError(
                message=f"Authentication failed: {e.response.text}",
                operation="authenticate",
            )
        except Exception as e:
            self._logger.error(f"Authentication error: {e}")
            raise DatabaseError(
                message=str(e),
                operation="authenticate",
            )
    
    async def close(self) -> None:
        """Close HTTP client connection."""
        if self._client:
            await self._client.aclose()
            self._client = None
            self._token = None
    
    async def get_records(
        self,
        collection: str,
        page: int = 1,
        per_page: int = 20,
        filter_query: Optional[str] = None,
        sort: Optional[str] = None,
        expand: Optional[str] = None,
    ) -> dict[str, Any]:
        """
        Get records from collection.
        
        Args:
            collection: Collection name.
            page: Page number (1-indexed).
            per_page: Records per page.
            filter_query: PocketBase filter expression.
            sort: Sort expression (e.g., "-created").
            expand: Relations to expand.
        
        Returns:
            Dict with 'items', 'page', 'perPage', 'totalItems', 'totalPages'.
        """
        params = {
            "page": page,
            "perPage": per_page,
        }
        
        if filter_query:
            params["filter"] = filter_query
        if sort:
            params["sort"] = sort
        if expand:
            params["expand"] = expand
        
        try:
            response = await self._client.get(
                f"/api/collections/{collection}/records",
                params=params,
            )
            response.raise_for_status()
            return response.json()
            
        except httpx.HTTPStatusError as e:
            raise DatabaseError(
                message=f"HTTP {e.response.status_code}: {e.response.text}",
                operation=f"get_records({collection})",
            )
    
    async def get_record(
        self,
        collection: str,
        record_id: str,
        expand: Optional[str] = None,
    ) -> Optional[dict[str, Any]]:
        """
        Get single record by ID.
        
        Args:
            collection: Collection name.
            record_id: Record identifier.
            expand: Relations to expand.
        
        Returns:
            Record data or None if not found.
        """
        params = {}
        if expand:
            params["expand"] = expand
        
        try:
            response = await self._client.get(
                f"/api/collections/{collection}/records/{record_id}",
                params=params,
            )
            
            if response.status_code == 404:
                return None
            
            response.raise_for_status()
            return response.json()
            
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return None
            raise DatabaseError(
                message=f"HTTP {e.response.status_code}",
                operation=f"get_record({collection}, {record_id})",
            )
    
    async def create_record(
        self,
        collection: str,
        data: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Create new record.
        
        Args:
            collection: Collection name.
            data: Record data.
        
        Returns:
            Created record with ID.
        """
        try:
            response = await self._client.post(
                f"/api/collections/{collection}/records",
                json=data,
            )
            response.raise_for_status()
            return response.json()
            
        except httpx.HTTPStatusError as e:
            raise DatabaseError(
                message=f"HTTP {e.response.status_code}: {e.response.text}",
                operation=f"create_record({collection})",
            )
    
    async def update_record(
        self,
        collection: str,
        record_id: str,
        data: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Update existing record.
        
        Args:
            collection: Collection name.
            record_id: Record identifier.
            data: Updated data.
        
        Returns:
            Updated record.
        """
        try:
            response = await self._client.patch(
                f"/api/collections/{collection}/records/{record_id}",
                json=data,
            )
            response.raise_for_status()
            return response.json()
            
        except httpx.HTTPStatusError as e:
            raise DatabaseError(
                message=f"HTTP {e.response.status_code}",
                operation=f"update_record({collection}, {record_id})",
            )
    
    async def delete_record(
        self,
        collection: str,
        record_id: str,
    ) -> bool:
        """
        Delete record.
        
        Args:
            collection: Collection name.
            record_id: Record identifier.
        
        Returns:
            True if deleted.
        """
        try:
            response = await self._client.delete(
                f"/api/collections/{collection}/records/{record_id}"
            )
            return response.status_code == 204
            
        except httpx.HTTPStatusError as e:
            raise DatabaseError(
                message=f"HTTP {e.response.status_code}",
                operation=f"delete_record({collection}, {record_id})",
            )
    
    async def get_first_record(
        self,
        collection: str,
        filter_query: str,
    ) -> Optional[dict[str, Any]]:
        """
        Get first record matching filter.
        
        Args:
            collection: Collection name.
            filter_query: PocketBase filter expression.
        
        Returns:
            First matching record or None.
        """
        result = await self.get_records(
            collection=collection,
            page=1,
            per_page=1,
            filter_query=filter_query,
        )
        
        items = result.get("items", [])
        return items[0] if items else None
```

---

### 5.11 Base PocketBase Repository

**File:** `app/repositories/pocketbase/base_repository.py`

```python
"""
Base PocketBase Repository.

Generic CRUD implementation for PocketBase collections.
"""

import logging
from typing import Any, Optional

from app.repositories.interfaces.base_repository import IBaseRepository
from app.repositories.pocketbase.client import PocketBaseClient


logger = logging.getLogger(__name__)


class PocketBaseRepository(IBaseRepository[dict[str, Any]]):
    """
    Generic PocketBase repository.
    
    Provides CRUD operations for any PocketBase collection.
    Extend this class for collection-specific repositories.
    
    Attributes:
        _client: PocketBase HTTP client.
        _collection: Collection name.
    """
    
    def __init__(
        self,
        client: PocketBaseClient,
        collection: str,
    ) -> None:
        """
        Initialize repository.
        
        Args:
            client: PocketBase client instance.
            collection: Collection name.
        """
        self._client = client
        self._collection = collection
        self._logger = logging.getLogger(f"{__name__}.{collection}")
    
    async def find_by_id(self, id: str) -> Optional[dict[str, Any]]:
        """Find record by ID."""
        self._logger.debug(f"Finding {self._collection} by ID: {id}")
        return await self._client.get_record(self._collection, id)
    
    async def find_all(
        self,
        skip: int = 0,
        limit: int = 20,
        filters: Optional[dict[str, Any]] = None,
        sort: Optional[str] = None,
    ) -> dict[str, Any]:
        """
        Find all records with pagination.
        
        Args:
            skip: Records to skip.
            limit: Max records to return.
            filters: Filter conditions (converted to PocketBase filter).
            sort: Sort expression.
        
        Returns:
            Dict with 'items' and 'total'.
        """
        self._logger.debug(
            f"Finding {self._collection}: skip={skip}, limit={limit}"
        )
        
        # Convert skip/limit to page/perPage
        page = (skip // limit) + 1 if limit > 0 else 1
        
        # Build filter query from dict
        filter_query = self._build_filter_query(filters) if filters else None
        
        result = await self._client.get_records(
            collection=self._collection,
            page=page,
            per_page=limit,
            filter_query=filter_query,
            sort=sort,
        )
        
        return {
            "items": result.get("items", []),
            "total": result.get("totalItems", 0),
        }
    
    async def create(self, data: dict[str, Any]) -> dict[str, Any]:
        """Create new record."""
        self._logger.debug(f"Creating {self._collection}")
        return await self._client.create_record(self._collection, data)
    
    async def update(
        self,
        id: str,
        data: dict[str, Any],
    ) -> Optional[dict[str, Any]]:
        """Update existing record."""
        self._logger.debug(f"Updating {self._collection}: {id}")
        
        # Check if exists first
        existing = await self.find_by_id(id)
        if not existing:
            return None
        
        return await self._client.update_record(self._collection, id, data)
    
    async def delete(self, id: str) -> bool:
        """Delete record."""
        self._logger.debug(f"Deleting {self._collection}: {id}")
        return await self._client.delete_record(self._collection, id)
    
    async def exists(self, id: str) -> bool:
        """Check if record exists."""
        record = await self.find_by_id(id)
        return record is not None
    
    async def find_one(
        self,
        filters: dict[str, Any],
    ) -> Optional[dict[str, Any]]:
        """
        Find single record matching filters.
        
        Args:
            filters: Filter conditions.
        
        Returns:
            First matching record or None.
        """
        filter_query = self._build_filter_query(filters)
        return await self._client.get_first_record(
            self._collection,
            filter_query,
        )
    
    def _build_filter_query(
        self,
        filters: Optional[dict[str, Any]],
    ) -> Optional[str]:
        """
        Build PocketBase filter query from dict.
        
        Args:
            filters: Dict of field -> value pairs.
        
        Returns:
            PocketBase filter string.
        
        Example:
            {"email": "test@example.com", "status": "active"}
            -> 'email = "test@example.com" && status = "active"'
        """
        if not filters:
            return None
        
        conditions = []
        for field, value in filters.items():
            if isinstance(value, str):
                conditions.append(f'{field} = "{value}"')
            elif isinstance(value, bool):
                conditions.append(f'{field} = {str(value).lower()}')
            elif value is None:
                conditions.append(f'{field} = null')
            else:
                conditions.append(f'{field} = {value}')
        
        return " && ".join(conditions)
```

---

### 5.12 Service Interface Example

**File:** `app/services/interfaces/user_service.py`

```python
"""
User Service Interface.

Defines contract for user business logic.
"""

from abc import ABC, abstractmethod
from typing import Any, Optional


class IUserService(ABC):
    """
    User service interface.
    
    Defines operations for user management.
    """
    
    @abstractmethod
    async def get_by_id(self, user_id: str) -> Optional[dict[str, Any]]:
        """Get user by ID."""
        pass
    
    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[dict[str, Any]]:
        """Get user by email."""
        pass
    
    @abstractmethod
    async def list_users(
        self,
        page: int = 1,
        page_size: int = 20,
    ) -> dict[str, Any]:
        """List users with pagination."""
        pass
    
    @abstractmethod
    async def create_user(self, data: dict[str, Any]) -> dict[str, Any]:
        """Create new user."""
        pass
    
    @abstractmethod
    async def update_user(
        self,
        user_id: str,
        data: dict[str, Any],
    ) -> Optional[dict[str, Any]]:
        """Update user."""
        pass
    
    @abstractmethod
    async def delete_user(self, user_id: str) -> bool:
        """Delete user."""
        pass
```

---

### 5.13 Service Implementation Example

**File:** `app/services/user_service.py`

```python
"""
User Service Implementation.

Business logic for user operations.
"""

import logging
from typing import Any, Optional

from app.core.exceptions import ConflictError, NotFoundError, ValidationError
from app.core.security import hash_password
from app.repositories.interfaces.user_repository import IUserRepository
from app.services.interfaces.user_service import IUserService


logger = logging.getLogger(__name__)


class UserService(IUserService):
    """
    User service implementation.
    
    Handles:
    - User CRUD operations
    - Email validation
    - Password hashing
    
    Attributes:
        _user_repo: User repository (injected).
    """
    
    def __init__(self, user_repository: IUserRepository) -> None:
        """
        Initialize user service.
        
        Args:
            user_repository: User repository instance.
        """
        self._user_repo = user_repository
        self._logger = logging.getLogger(__name__)
    
    async def get_by_id(self, user_id: str) -> Optional[dict[str, Any]]:
        """
        Get user by ID.
        
        Args:
            user_id: User identifier.
        
        Returns:
            User data or None.
        """
        self._logger.debug(f"Getting user by ID: {user_id}")
        return await self._user_repo.find_by_id(user_id)
    
    async def get_by_email(self, email: str) -> Optional[dict[str, Any]]:
        """
        Get user by email.
        
        Args:
            email: User email address.
        
        Returns:
            User data or None.
        """
        self._logger.debug(f"Getting user by email: {email}")
        return await self._user_repo.find_by_email(email)
    
    async def list_users(
        self,
        page: int = 1,
        page_size: int = 20,
    ) -> dict[str, Any]:
        """
        List users with pagination.
        
        Args:
            page: Page number (1-indexed).
            page_size: Items per page.
        
        Returns:
            Dict with 'items' and 'total'.
        """
        self._logger.debug(f"Listing users: page={page}, size={page_size}")
        
        skip = (page - 1) * page_size
        return await self._user_repo.find_all(skip=skip, limit=page_size)
    
    async def create_user(self, data: dict[str, Any]) -> dict[str, Any]:
        """
        Create new user.
        
        Args:
            data: User data including email and password.
        
        Returns:
            Created user (without password).
        
        Raises:
            ValidationError: If email invalid.
            ConflictError: If email already exists.
        """
        self._logger.info(f"Creating user: {data.get('email')}")
        
        # Validate email
        email = data.get("email", "").lower().strip()
        if not email or "@" not in email:
            raise ValidationError(
                message="Valid email is required",
                field="email",
            )
        
        # Check if email exists
        existing = await self._user_repo.find_by_email(email)
        if existing:
            raise ConflictError(
                message=f"User with email '{email}' already exists",
            )
        
        # Hash password
        password = data.get("password")
        if not password:
            raise ValidationError(
                message="Password is required",
                field="password",
            )
        
        # Prepare user data
        user_data = {
            "email": email,
            "password": hash_password(password),
            "name": data.get("name", ""),
            "is_active": True,
        }
        
        # Create user
        created = await self._user_repo.create(user_data)
        
        # Remove password from response
        created.pop("password", None)
        
        self._logger.info(f"User created: {created.get('id')}")
        return created
    
    async def update_user(
        self,
        user_id: str,
        data: dict[str, Any],
    ) -> Optional[dict[str, Any]]:
        """
        Update user.
        
        Args:
            user_id: User identifier.
            data: Updated data.
        
        Returns:
            Updated user or None if not found.
        """
        self._logger.info(f"Updating user: {user_id}")
        
        # Check exists
        existing = await self._user_repo.find_by_id(user_id)
        if not existing:
            return None
        
        # If updating email, check not taken
        new_email = data.get("email")
        if new_email and new_email != existing.get("email"):
            taken = await self._user_repo.find_by_email(new_email)
            if taken:
                raise ConflictError(
                    message=f"Email '{new_email}' is already taken",
                )
        
        # If updating password, hash it
        if "password" in data:
            data["password"] = hash_password(data["password"])
        
        # Update
        updated = await self._user_repo.update(user_id, data)
        
        # Remove password from response
        if updated:
            updated.pop("password", None)
        
        return updated
    
    async def delete_user(self, user_id: str) -> bool:
        """
        Delete user.
        
        Args:
            user_id: User identifier.
        
        Returns:
            True if deleted.
        """
        self._logger.info(f"Deleting user: {user_id}")
        return await self._user_repo.delete(user_id)
```

---

### 5.14 API Route Example

**File:** `app/api/v1/users.py`

```python
"""
User API Endpoints.

Handles user CRUD operations via HTTP.
"""

import logging
from typing import Annotated

from fastapi import APIRouter, Depends, Query, status

from app.core.dependencies import get_current_user, get_user_service
from app.core.responses import success_response, paginated_response
from app.core.exceptions import NotFoundError
from app.schemas.user import UserCreate, UserUpdate, UserResponse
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
    """
    List all users.
    
    Requires authentication.
    
    Args:
        page: Page number.
        page_size: Items per page.
    
    Returns:
        Paginated list of users.
    """
    logger.info(f"Listing users: page={page}")
    
    result = await user_service.list_users(page=page, page_size=page_size)
    
    return paginated_response(
        data=result["items"],
        total=result["total"],
        page=page,
        page_size=page_size,
        message="Users retrieved successfully",
    )


@router.get("/me", response_model=dict)
async def get_current_user_profile(
    current_user: Annotated[dict, Depends(get_current_user)],
) -> dict:
    """
    Get current user profile.
    
    Returns:
        Current user data.
    """
    return success_response(
        data=current_user,
        message="Profile retrieved successfully",
    )


@router.get("/{user_id}", response_model=dict)
async def get_user(
    user_id: str,
    user_service: Annotated[UserService, Depends(get_user_service)],
    current_user: Annotated[dict, Depends(get_current_user)],
) -> dict:
    """
    Get user by ID.
    
    Args:
        user_id: User identifier.
    
    Returns:
        User data.
    
    Raises:
        NotFoundError: If user not found.
    """
    logger.info(f"Getting user: {user_id}")
    
    user = await user_service.get_by_id(user_id)
    if not user:
        raise NotFoundError(resource="User", identifier=user_id)
    
    return success_response(
        data=user,
        message="User retrieved successfully",
    )


@router.post("", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_data: UserCreate,
    user_service: Annotated[UserService, Depends(get_user_service)],
) -> dict:
    """
    Create new user.
    
    Args:
        user_data: User creation data.
    
    Returns:
        Created user.
    """
    logger.info(f"Creating user: {user_data.email}")
    
    user = await user_service.create_user(user_data.model_dump())
    
    return success_response(
        data=user,
        message="User created successfully",
    )


@router.patch("/{user_id}", response_model=dict)
async def update_user(
    user_id: str,
    user_data: UserUpdate,
    user_service: Annotated[UserService, Depends(get_user_service)],
    current_user: Annotated[dict, Depends(get_current_user)],
) -> dict:
    """
    Update user.
    
    Args:
        user_id: User identifier.
        user_data: Updated data.
    
    Returns:
        Updated user.
    """
    logger.info(f"Updating user: {user_id}")
    
    # Only include fields that were provided
    update_data = user_data.model_dump(exclude_unset=True)
    
    user = await user_service.update_user(user_id, update_data)
    if not user:
        raise NotFoundError(resource="User", identifier=user_id)
    
    return success_response(
        data=user,
        message="User updated successfully",
    )


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: str,
    user_service: Annotated[UserService, Depends(get_user_service)],
    current_user: Annotated[dict, Depends(get_current_user)],
) -> None:
    """
    Delete user.
    
    Args:
        user_id: User identifier.
    """
    logger.info(f"Deleting user: {user_id}")
    
    deleted = await user_service.delete_user(user_id)
    if not deleted:
        raise NotFoundError(resource="User", identifier=user_id)
```

---

## 6. Pydantic Schemas

### 6.1 Common Schemas

**File:** `app/schemas/common.py`

```python
"""
Common Pydantic Schemas.

Shared schemas used across the application.
"""

from typing import Any, Generic, Optional, TypeVar

from pydantic import BaseModel, Field


T = TypeVar("T")


class PaginationParams(BaseModel):
    """Pagination query parameters."""
    
    page: int = Field(default=1, ge=1, description="Page number")
    page_size: int = Field(default=20, ge=1, le=100, description="Items per page")


class PaginationMeta(BaseModel):
    """Pagination metadata."""
    
    total: int = Field(description="Total items")
    page: int = Field(description="Current page")
    page_size: int = Field(description="Items per page")
    total_pages: int = Field(description="Total pages")
    has_next: bool = Field(description="Has next page")
    has_prev: bool = Field(description="Has previous page")


class SuccessResponse(BaseModel, Generic[T]):
    """Standard success response."""
    
    success: bool = Field(default=True)
    message: str = Field(default="Success")
    data: T
    meta: Optional[dict[str, Any]] = Field(default=None)


class ErrorDetail(BaseModel):
    """Error detail."""
    
    code: str = Field(description="Error code")
    message: str = Field(description="Error message")
    details: Optional[Any] = Field(default=None)


class ErrorResponse(BaseModel):
    """Standard error response."""
    
    success: bool = Field(default=False)
    error: ErrorDetail
```

### 6.2 User Schemas

**File:** `app/schemas/user.py`

```python
"""
User Pydantic Schemas.

Request and response models for user endpoints.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    """Base user fields."""
    
    email: EmailStr = Field(description="User email address")
    name: Optional[str] = Field(default=None, description="User display name")


class UserCreate(UserBase):
    """User creation request."""
    
    password: str = Field(
        min_length=8,
        description="Password (min 8 characters)",
    )


class UserUpdate(BaseModel):
    """User update request."""
    
    email: Optional[EmailStr] = Field(default=None)
    name: Optional[str] = Field(default=None)
    password: Optional[str] = Field(default=None, min_length=8)


class UserResponse(UserBase):
    """User response."""
    
    id: str = Field(description="User ID")
    is_active: bool = Field(default=True)
    created: datetime = Field(description="Creation timestamp")
    updated: datetime = Field(description="Last update timestamp")
    
    class Config:
        from_attributes = True
```

---

## 7. Environment Configuration

### 7.1 `.env.example`

```bash
# =============================================================================
# APPLICATION
# =============================================================================
APP_NAME="FastAPI Boilerplate"
APP_ENV=development
DEBUG=true

# =============================================================================
# POCKETBASE
# =============================================================================
POCKETBASE_URL=http://localhost:8090
POCKETBASE_ADMIN_EMAIL=admin@example.com
POCKETBASE_ADMIN_PASSWORD=securepassword123

# =============================================================================
# JWT
# =============================================================================
JWT_SECRET_KEY=your-256-bit-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=30
JWT_REFRESH_TOKEN_EXPIRE_DAYS=7

# =============================================================================
# CORS
# =============================================================================
CORS_ORIGINS=["http://localhost:3000","http://localhost:8080"]

# =============================================================================
# LOGGING
# =============================================================================
LOG_LEVEL=INFO
```

---

## 8. Dependencies

### 8.1 `requirements.txt`

```txt
# Web Framework
fastapi==0.109.0
uvicorn[standard]==0.27.0

# Data Validation
pydantic==2.5.3
pydantic-settings==2.1.0

# HTTP Client
httpx==0.26.0

# Authentication
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4

# Utilities
python-dateutil==2.8.2
python-dotenv==1.0.0
```

### 8.2 `requirements-dev.txt`

```txt
-r requirements.txt

# Testing
pytest==7.4.4
pytest-asyncio==0.23.3
pytest-cov==4.1.0

# Code Quality
black==23.12.1
isort==5.13.2
flake8==7.0.0
mypy==1.8.0

# Pre-commit
pre-commit==3.6.0
```

---

## 9. Quick Start Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run development server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Run tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Format code
black app/
isort app/

# Type check
mypy app/

# Lint
flake8 app/
```

---

## 10. Implementation Checklist

### Phase 1: Core Setup
- [ ] Create folder structure
- [ ] Implement `core/config.py`
- [ ] Implement `core/logging_config.py`
- [ ] Implement `core/exceptions.py`
- [ ] Implement `core/responses.py`
- [ ] Implement `core/error_handler.py`
- [ ] Implement `core/security.py`
- [ ] Create `main.py`

### Phase 2: Database Layer
- [ ] Implement `repositories/pocketbase/client.py`
- [ ] Implement `repositories/interfaces/base_repository.py`
- [ ] Implement `repositories/pocketbase/base_repository.py`

### Phase 3: User Module (Example)
- [ ] Implement `repositories/interfaces/user_repository.py`
- [ ] Implement `repositories/pocketbase/user_repository.py`
- [ ] Implement `services/interfaces/user_service.py`
- [ ] Implement `services/user_service.py`
- [ ] Implement `schemas/user.py`
- [ ] Implement `api/v1/users.py`

### Phase 4: Authentication
- [ ] Implement `services/interfaces/auth_service.py`
- [ ] Implement `services/auth_service.py`
- [ ] Implement `schemas/auth.py`
- [ ] Implement `api/v1/auth.py`
- [ ] Implement `core/dependencies.py`

### Phase 5: Testing
- [ ] Create `tests/conftest.py`
- [ ] Write unit tests
- [ ] Write integration tests

---

## Summary

This boilerplate provides:

| Feature | Benefit |
|---------|---------|
| **Clean Architecture** | Easy to understand, maintain, and scale |
| **SOLID Principles** | Flexible, testable, extensible code |
| **Dependency Injection** | Loose coupling, easy mocking |
| **Repository Pattern** | Database-agnostic, swappable implementations |
| **Pydantic Validation** | Type-safe request/response handling |
| **Structured Logging** | Easy debugging and monitoring |
| **Consistent Responses** | Predictable API format |
| **JWT Authentication** | Secure access control |

---

**Version:** 1.0.0  
**Purpose:** Production-ready FastAPI + PocketBase boilerplate for AI code generation