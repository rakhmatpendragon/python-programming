"""
tests/test_machines.py
======================
Unit tests for BaseVendingMachine, SnackMachine, ElectronicsMachine.

Strategy
--------
  • capsys  — capture stdout without printing to terminal
  • monkeypatch  — stub out time.sleep so tests run instantly
  • Each test group is isolated via fresh fixtures

Run:  python -m pytest tests/test_machines.py -v
"""

import pytest
from vending.models import Product
from vending.base import BaseVendingMachine
from vending.machines import SnackMachine, ElectronicsMachine


# ── Helpers / Fixtures ────────────────────────────────────────

@pytest.fixture(autouse=True)
def fast_sleep(monkeypatch):
    """Stub time.sleep so purchase() doesn't slow tests."""
    monkeypatch.setattr("vending.base.time.sleep", lambda _: None)


@pytest.fixture
def snack() -> SnackMachine:
    return SnackMachine(machine_id="T-001", location="Test Lab")


@pytest.fixture
def elec() -> ElectronicsMachine:
    return ElectronicsMachine(machine_id="T-002", location="Test Lab")


@pytest.fixture
def chips(snack) -> Product:
    """Load one product into snack machine and return it."""
    p = Product("Lays", 12_000, "Chips", "🥔", quantity=3)
    snack.load_product(p)
    return p


# ── Inheritance & abstract method contract ────────────────────

class TestInheritance:
    def test_snack_is_base(self, snack):
        assert isinstance(snack, BaseVendingMachine)

    def test_elec_is_base(self, elec):
        assert isinstance(elec, BaseVendingMachine)

    def test_cannot_instantiate_base(self):
        with pytest.raises(TypeError):
            BaseVendingMachine("X", "Y", 10)  # abstract — must fail

    def test_snack_machine_type(self, snack):
        assert "SNACK" in snack.get_machine_type()

    def test_elec_machine_type(self, elec):
        assert "ELECTRONICS" in elec.get_machine_type()


# ── Class attributes ──────────────────────────────────────────

class TestClassAttributes:
    def test_company_name_shared(self, snack, elec):
        assert snack.company_name == elec.company_name == "RkhVend Co."

    def test_total_machines_increments(self):
        before = BaseVendingMachine.total_machines_created
        SnackMachine("TEMP", "Nowhere")
        assert BaseVendingMachine.total_machines_created == before + 1

    def test_get_company_info_contains_name(self):
        info = BaseVendingMachine.get_company_info()
        assert "RkhVend Co." in info


# ── Instance attributes ───────────────────────────────────────

class TestInstanceAttributes:
    def test_snack_capacity(self, snack):
        assert snack.capacity == 12

    def test_elec_capacity(self, elec):
        assert elec.capacity == 8

    def test_snack_has_cold_storage(self, snack):
        assert snack.has_cold_storage is True

    def test_elec_warranty_days(self, elec):
        assert elec.warranty_days == 7

    def test_initial_balance_zero(self, snack):
        assert snack.balance == 0.0

    def test_initial_revenue_zero(self, snack):
        assert snack.total_revenue == 0.0

    def test_initial_transaction_count_zero(self, snack):
        assert snack.transaction_count == 0


# ── load_product ──────────────────────────────────────────────

class TestLoadProduct:
    def test_product_appears_in_inventory(self, snack):
        p = Product("Cola", 9_000, "Drinks", "🥤", quantity=2)
        snack.load_product(p)
        assert "Cola" in snack.inventory

    def test_restock_existing_product(self, snack, chips):
        original_qty = snack.inventory["Lays"].quantity
        extra = Product("Lays", 12_000, "Chips", "🥔", quantity=5)
        snack.load_product(extra)
        assert snack.inventory["Lays"].quantity == original_qty + 5

    def test_capacity_limit(self, capsys):
        tiny = SnackMachine("TINY", "Box")
        tiny.capacity = 1
        tiny.load_product(Product("A", 1_000, "X", "🔵", quantity=1))
        tiny.load_product(Product("B", 2_000, "X", "🟢", quantity=1))
        out = capsys.readouterr().out
        assert "Capacity full" in out


# ── insert_money & balance ────────────────────────────────────

class TestInsertMoney:
    def test_balance_increases(self, snack):
        snack.insert_money(10_000)
        assert snack.balance == 10_000

    def test_multiple_inserts_accumulate(self, snack):
        snack.insert_money(5_000)
        snack.insert_money(7_000)
        assert snack.balance == 12_000

    def test_zero_amount_rejected(self, snack, capsys):
        snack.insert_money(0)
        assert snack.balance == 0
        assert "positive" in capsys.readouterr().out

    def test_negative_amount_rejected(self, snack, capsys):
        snack.insert_money(-500)
        assert snack.balance == 0


# ── purchase ──────────────────────────────────────────────────

class TestPurchase:
    def test_successful_purchase_returns_product(self, snack, chips):
        snack.insert_money(12_000)
        result = snack.purchase("Lays")
        assert result is not None
        assert result.name == "Lays"

    def test_revenue_recorded_after_purchase(self, snack, chips):
        snack.insert_money(12_000)
        snack.purchase("Lays")
        assert snack.total_revenue == 12_000

    def test_transaction_count_increments(self, snack, chips):
        snack.insert_money(12_000)
        snack.purchase("Lays")
        assert snack.transaction_count == 1

    def test_balance_reduced_after_purchase(self, snack, chips):
        snack.insert_money(20_000)
        snack.purchase("Lays")
        assert snack.balance == 0   # change dispensed

    def test_product_quantity_decrements(self, snack, chips):
        snack.insert_money(12_000)
        snack.purchase("Lays")
        assert snack.inventory["Lays"].quantity == 2

    def test_insufficient_balance_returns_none(self, snack, chips, capsys):
        snack.insert_money(5_000)
        result = snack.purchase("Lays")
        assert result is None
        assert "Insufficient" in capsys.readouterr().out

    def test_unknown_product_returns_none(self, snack, capsys):
        snack.insert_money(10_000)
        result = snack.purchase("Ghost Item")
        assert result is None
        assert "not found" in capsys.readouterr().out

    def test_out_of_stock_returns_none(self, snack, capsys):
        p = Product("Empty", 5_000, "Test", "🧪", quantity=0)
        snack.load_product(p)
        snack.insert_money(5_000)
        result = snack.purchase("Empty")
        assert result is None
        assert "out of stock" in capsys.readouterr().out


# ── cancel_transaction ────────────────────────────────────────

class TestCancelTransaction:
    def test_balance_resets_to_zero(self, snack):
        snack.insert_money(15_000)
        snack.cancel_transaction()
        assert snack.balance == 0

    def test_cancel_with_no_balance(self, snack, capsys):
        snack.cancel_transaction()
        assert "Nothing to cancel" in capsys.readouterr().out


# ── display_welcome (smoke test) ──────────────────────────────

class TestDisplayWelcome:
    def test_snack_welcome_prints_something(self, snack, capsys):
        snack.display_welcome()
        assert len(capsys.readouterr().out) > 0

    def test_elec_welcome_prints_something(self, elec, capsys):
        elec.display_welcome()
        assert len(capsys.readouterr().out) > 0
