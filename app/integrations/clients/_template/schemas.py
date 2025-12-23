"""Schemas for template integration."""

from pydantic import BaseModel


class ExternalResource(BaseModel):
    id: str
    name: str

