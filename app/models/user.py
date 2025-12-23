"""User domain model."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class User:
    id: str
    email: str
    name: Optional[str] = None
    is_active: bool = True
    created: Optional[datetime] = None
    updated: Optional[datetime] = None

