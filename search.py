"""Keyword search over the product catalog."""

from __future__ import annotations

import re
from collections.abc import Sequence

from catalog.data import Product, load_products

MAX_LIMIT = 100
_WORD = re.compile(r"[a-z0-9]+")


def _words(text: str) -> set[str]:
    return set(_WORD.findall(text.lower()))


def search(
    query: str,
    *,
    brand: str | None = None,
    limit: int = 20,
    products: Sequence[Product] | None = None,
) -> list[Product]:
    """Return products matching the query, best matches first.

    A product's score is how many query words appear in its name, brand or
    category. Ties are broken by lower price, then by id, so results are stable.

    If brand is given, only that brand's products are returned (case-insensitive).
    A missing or blank brand means no filter, so every matching product is returned.
    """
    if not isinstance(query, str):
        raise TypeError("query must be a string")
    if not 1 <= limit <= MAX_LIMIT:
        raise ValueError(f"limit must be between 1 and {MAX_LIMIT}")

    terms = _words(query)
    if not terms:
        return []

    wanted_brand = brand.strip().lower() if brand else ""

    catalog = products if products is not None else load_products()
    scored: list[tuple[int, Product]] = []
    for product in catalog:
        if wanted_brand and product.brand.lower() != wanted_brand:
            continue
        score = len(terms & _words(f"{product.name} {product.brand} {product.category}"))
        if score:
            scored.append((score, product))

    scored.sort(key=lambda item: (-item[0], item[1].price, item[1].id))
    return [product for _, product in scored[:limit]]
