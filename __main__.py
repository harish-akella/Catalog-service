"""Command line entry point: python -m catalog "running shoes"."""

from __future__ import annotations

import argparse

from catalog.search import search


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="catalog", description="Search the product catalog.")
    parser.add_argument("query", help='what to search for, e.g. "running shoes"')
    parser.add_argument("--brand", help="only show this brand, e.g. Nike")
    parser.add_argument("--limit", type=int, default=20, help="maximum results (1-100)")
    args = parser.parse_args(argv)

    try:
        results = search(args.query, brand=args.brand, limit=args.limit)
    except ValueError as exc:
        parser.error(str(exc))

    print(f'{len(results)} results for "{args.query}"')
    for product in results:
        print(f"  {product.name:<26} {product.brand:<8} INR {product.price:,}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
