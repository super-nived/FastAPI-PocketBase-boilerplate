"""Adapter to normalize external API responses."""


def adapt_resource(payload: dict) -> dict:
    """Example adapter."""
    return {
        "id": payload.get("id"),
        "name": payload.get("name"),
    }

