"""
vending/base.py
===============
Abstract base class that defines the contract every vending machine 
must honour. Contains:
  • Class attributes  (shared state across all instances)
  • Instance attributes (per-object state)
  • @classmethod        (operates on the class itself)
  • @abstractmethod     (subclasses MUST override these)
  • Concrete shared methods reused by all machine types
"""

from abc import ABC, abstractmethod
from typing import Optional
import time

from .models import Product


class BaseVendingMachine(ABC) :
    """
    Abstract base for all vending machine varaints.

    Subclasses must implement:
        • display_welcome()  - print a machine-specific banner
        • get_machine_type() - return a label string
    """

    # ── Class attributes — shared across every instance ───────
    total_machines_created: int = 0
    company_name: str = "RkhVend Co."

    # ── Constructor ───────────────────────────────────────────

    def __init__(self, machine_id: str, location: str, capacity: int) -> None:
        # Instance attributes - unique to each object
        self.machine_id: str = machine_id
        self.location: str = location 
        self.capacity: int = capacity

        self._inventory: dict[str, Product] = {}
        self._balance: float = 0.0
        self._total_revenue: float = 0.0
        self._transaction_log: list[str] = []

        # Update the shared class-level counter
        BaseVendingMachine.total_machines_created += 1

    # ── Class method — called on the class, not an instance ───

    @classmethod
    def get_company_info(cls) -> str:
        """Return a summary string about the company and fleet size."""
        return (
            f"Company          : {cls.company_name}\n"
            f"Machines deployed: {cls.total_machines_created}"
        )

    # ── Abstract methods — subclasses must override ───────────

    @abstractmethod
    def display_welcome(self) -> None:
        """Print a welcome banner unique to this machine type."""

    @abstractmethod
    def get_machine_type(self) -> str:
        """Return the type label string for display purposes."""

    # ── Inventory management ──────────────────────────────────

    def load_product(self, product: Product) -> None:
        """
        Add a new product slot or restock an existing one.
        Enforces capacity limit.
        """
        if product.name in self._inventory:
            self._inventory[product.name].restock(product.quantity)
            print(f"  ✔ Restocked '{product.name}' (+{product.quantity})")
        elif len(self._inventory) >= self.capacity:
            print(
                f"  ✘ Capacity full ({self.capacity} slots). "
                f"Cannot add '{product.name}'."
            )
        else:
            self._inventory[product.name] = product
            print(f"  ✔ Loaded '{product.name}' into slot.")

    def show_inventory(self) -> None:
        """Print a categorised inventory table to stdout."""
        print(f"\n{'─'*55}")
        print(f"  {self.get_machine_type()} │ {self.location} │ ID: {self.machine_id}")
        print(f"{'─'*55}")

        if not self._inventory:
            print("  (empty)")
        else:
            categories: dict[str, list[Product]] = {}
            for product in self._inventory.values():
                categories.setdefault(product.category, []).append(product)

            for category, products in categories.items():
                print(f"\n  ▸ {category.upper()}")
                for product in products:
                    print(f"    {product}")

        print(f"{'─'*55}")

    # ── Transaction methods ───────────────────────────────────

    def insert_money(self, amount: float) -> None:
        """Simulate a user inserting physical cash."""
        if amount <= 0:
            print("  ✘ Insert a positive amount.")
            return
        self._balance += amount
        print(f"  💵 Inserted Rp{amount:,.0f}  │  Balance: Rp{self._balance:,.0f}")

    def purchase(self, product_name: str) -> Optional[Product]:
        """
        Attempt to buy a product by name.

        Returns the Product on success, or None on any failure.
        Dispenses change automatically.
        """
        product = self._inventory.get(product_name)

        if not product:
            print(f"  ✘ '{product_name}' not found.")
            return None
        if not product.is_available():
            print(f"  ✘ '{product.name}' is out of stock.")
            return None
        if self._balance < product.price:
            shortage = product.price - self._balance
            print(f"  ✘ Insufficient balance. Need Rp{shortage:,.0f} more.")
            return None

        product.sell_one()
        self._balance -= product.price
        self._total_revenue += product.price
        self._transaction_log.append(
            f"[SOLD] {product.emoji} {product.name} @ Rp{product.price:,.0f}"
        )

        print(f"\n  ✅ Dispensing {product.emoji} {product.name} ...")
        time.sleep(0.4)

        if self._balance > 0:
            print(f"  💰 Change returned: Rp{self._balance:,.0f}")
            self._balance = 0.0

        return product

    def cancel_transaction(self) -> None:
        """Return inserted money and reset the session balance."""
        if self._balance > 0:
            print(f"  ↩ Transaction cancelled. Returning Rp{self._balance:,.0f}")
            self._balance = 0.0
        else:
            print("  ↩ Nothing to cancel.")

    # ── Reporting ─────────────────────────────────────────────

    def show_revenue(self) -> None:
        """Print revenue summary and recent transaction history."""
        print(f"\n{'─'*55}")
        print(f"  💹 REVENUE REPORT — {self.machine_id}")
        print(f"{'─'*55}")
        print(f"  Total Revenue : Rp{self._total_revenue:,.0f}")
        print(f"  Transactions  : {len(self._transaction_log)}")
        if self._transaction_log:
            print("\n  Recent Sales:")
            for entry in self._transaction_log[-5:]:
                print(f"    • {entry}")
        print(f"{'─'*55}")

    # ── Read-only properties (safe for tests) ─────────────────

    @property
    def balance(self) -> float:
        return self._balance

    @property
    def total_revenue(self) -> float:
        return self._total_revenue

    @property
    def transaction_count(self) -> int:
        return len(self._transaction_log)

    @property
    def inventory(self) -> dict[str, Product]:
        """Return a shallow copy so callers cannot mutate internal state."""
        return dict(self._inventory)