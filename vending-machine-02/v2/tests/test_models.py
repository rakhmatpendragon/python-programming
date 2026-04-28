"""
tests/test_models.py
====================
Unit tests for the Product dataclass.
No machine instances needed — pure data layer tests.

Run:  python -m pytest tests/test_models.py -v
"""

import pytest
from vending.models import Product


# ── Fixtures ──────────────────────────────────────────────────

@pytest.fixture
def product() -> Product:
    """A standard in-stock product."""
    return Product("Lays Original", 12_000, "Chips", "🥔", quantity=3)


@pytest.fixture
def empty_product() -> Product:
    """A product with zero stock."""
    return Product("Oreo Cookies", 15_000, "Biscuits", "🍪", quantity=0)


# ── Availability ──────────────────────────────────────────────

class TestAvailability:
    def test_available_when_quantity_positive(self, product):
        assert product.is_available() is True

    def test_not_available_when_quantity_zero(self, empty_product):
        assert empty_product.is_available() is False


# ── sell_one ──────────────────────────────────────────────────

class TestSellOne:
    def test_decrements_quantity(self, product):
        product.sell_one()
        assert product.quantity == 2

    def test_increments_sales_count(self, product):
        product.sell_one()
        assert product.sales_count == 1

    def test_raises_when_out_of_stock(self, empty_product):
        with pytest.raises(ValueError, match="out of stock"):
            empty_product.sell_one()

    def test_multiple_sells(self, product):
        product.sell_one()
        product.sell_one()
        assert product.quantity == 1
        assert product.sales_count == 2


# ── restock ───────────────────────────────────────────────────

class TestRestock:
    def test_increases_quantity(self, product):
        product.restock(5)
        assert product.quantity == 8

    def test_raises_on_zero(self, product):
        with pytest.raises(ValueError, match="must be positive"):
            product.restock(0)

    def test_raises_on_negative(self, product):
        with pytest.raises(ValueError, match="must be positive"):
            product.restock(-3)

    def test_restock_empty_product(self, empty_product):
        empty_product.restock(2)
        assert empty_product.is_available() is True


# ── Dataclass behaviour ───────────────────────────────────────

class TestDataclassBehaviour:
    def test_equality_same_values(self):
        """Dataclass __eq__ compares field values, not identity."""
        a = Product("X", 10_000, "Cat", "🧪", quantity=1)
        b = Product("X", 10_000, "Cat", "🧪", quantity=1)
        assert a == b

    def test_inequality_different_price(self):
        a = Product("X", 10_000, "Cat", "🧪", quantity=1)
        b = Product("X", 20_000, "Cat", "🧪", quantity=1)
        assert a != b

    def test_repr_excludes_sales_count(self, product):
        """sales_count is field(repr=False) — must not appear in repr."""
        assert "sales_count" not in repr(product)

    def test_repr_includes_name(self, product):
        assert "Lays Original" in repr(product)

    def test_str_shows_quantity(self, product):
        assert "3 left" in str(product)

    def test_str_shows_out_of_stock(self, empty_product):
        assert "OUT OF STOCK" in str(empty_product)
