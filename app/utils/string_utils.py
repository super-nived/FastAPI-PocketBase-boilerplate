"""String helpers."""

import re


def slugify(value: str) -> str:
    """Simple slugify implementation."""
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")

