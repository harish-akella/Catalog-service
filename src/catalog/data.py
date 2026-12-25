"""Loads the product catalog bundled with the package."""

from __future__ import annotations

import json
from dataclasses import dataclass
from functools import lru_cache
from importlib import resources


@dataclass(frozen=True)
class Product:
    id: str
    name: str
    brand: str
    category: str
    price: int  # in INR


@lru_cache(maxsize=1)
def load_products() -> tuple[Product, ...]:
    """Read products.json once and cache it for the life of the process."""
    raw = resources.files("catalog").joinpath("products.json").read_text(encoding="utf-8")
    return tuple(Product(**item) for item in json.loads(raw))
