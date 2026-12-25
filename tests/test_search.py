import pytest

from catalog.data import Product, load_products
from catalog.search import search

SAMPLE = [
    Product("a", "Pegasus 41", "Nike", "Running shoes", 11895),
    Product("b", "Ultraboost Light", "Adidas", "Running shoes", 16999),
    Product("c", "Stan Smith", "Adidas", "Casual shoes", 8999),
]


def test_finds_matching_products():
    names = [p.name for p in search("running shoes", products=SAMPLE)]
    assert names == ["Pegasus 41", "Ultraboost Light", "Stan Smith"]


def test_best_match_first_then_cheapest():
    results = search("running shoes", products=SAMPLE)
    # Both running shoes match two words; the cheaper one comes first.
    assert results[0].id == "a"
    # Stan Smith only matches "shoes", so it is last.
    assert results[-1].id == "c"


def test_is_case_insensitive():
    assert search("RUNNING", products=SAMPLE) == search("running", products=SAMPLE)


def test_blank_query_returns_nothing():
    assert search("   ", products=SAMPLE) == []


def test_no_match_returns_empty_list():
    assert search("laptop", products=SAMPLE) == []


def test_limit_caps_results():
    assert len(search("shoes", limit=1, products=SAMPLE)) == 1


@pytest.mark.parametrize("bad_limit", [0, 101])
def test_rejects_bad_limit(bad_limit):
    with pytest.raises(ValueError):
        search("shoes", limit=bad_limit, products=SAMPLE)


def test_rejects_non_string_query():
    with pytest.raises(TypeError):
        search(None, products=SAMPLE)  # type: ignore[arg-type]


def test_brand_filter_keeps_only_that_brand():
    results = search("shoes", brand="Adidas", products=SAMPLE)
    assert {p.brand for p in results} == {"Adidas"}
    assert len(results) == 2


def test_brand_filter_is_case_insensitive():
    assert search("shoes", brand="nike", products=SAMPLE) == search(
        "shoes", brand="NIKE", products=SAMPLE
    )


@pytest.mark.parametrize("no_brand", [None, "", "   "])
def test_empty_brand_returns_all_results(no_brand):
    # Review question on the PR: "What if brand is empty?" -> show everything.
    assert search("shoes", brand=no_brand, products=SAMPLE) == search("shoes", products=SAMPLE)


def test_unknown_brand_returns_nothing():
    assert search("shoes", brand="Reebok", products=SAMPLE) == []


def test_bundled_catalog_loads():
    assert len(load_products()) > 0
