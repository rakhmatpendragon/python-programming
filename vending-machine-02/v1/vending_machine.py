"""
╔══════════════════════════════════════════════════════════════╗
║           VENDING MACHINE - OOP Python Implementation        ║
║  Demonstrates: Class & Object, Class Methods, Inheritance,   ║
║  Instance & Class Attributes, Abstract Methods, Dataclasses  ║
╚══════════════════════════════════════════════════════════════╝
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Optional
import time
import os


# ─────────────────────────────────────────────────────────────
# DATACLASS — Product blueprint (lightweight data container)
# ─────────────────────────────────────────────────────────────
@dataclass
class Product:
    """Represents a product stored in the vending machine."""
    name: str
    price: float
    category: str
    emoji: str
    quantity: int = 0
    sales_count: int = field(default=0, repr=False)

    def is_available(self) -> bool:
        return self.quantity > 0

    def sell_one(self) -> None:
        if not self.is_available():
            raise ValueError(f"'{self.name}' is out of stock.")
        self.quantity -= 1
        self.sales_count += 1

    def restock(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Restock amount must be positive.")
        self.quantity += amount

    def __str__(self) -> str:
        status = f"{self.quantity} left" if self.is_available() else "OUT OF STOCK"
        return f"{self.emoji}  {self.name:<18} Rp{self.price:>9,.0f}   [{status}]"


# ─────────────────────────────────────────────────────────────
# ABSTRACT BASE CLASS — defines the vending machine contract
# ─────────────────────────────────────────────────────────────
class BaseVendingMachine(ABC):
    """Abstract base class for all vending machine types."""

    # Class attribute — shared across all instances
    total_machines_created: int = 0
    company_name: str = "RkhVend Co."

    def __init__(self, machine_id: str, location: str, capacity: int):
        # Instance attributes — unique to each object
        self.machine_id = machine_id
        self.location = location
        self.capacity = capacity
        self._inventory: dict[str, Product] = {}
        self._balance: float = 0.0          # inserted money
        self._total_revenue: float = 0.0
        self._transaction_log: list[str] = []

        # Increment class-level counter
        BaseVendingMachine.total_machines_created += 1

    # ── Class method — operates on the class itself ──────────
    @classmethod
    def get_company_info(cls) -> str:
        return (f"Company : {cls.company_name}\n"
                f"Machines deployed: {cls.total_machines_created}")

    # ── Abstract methods — must be implemented by subclasses ─
    @abstractmethod
    def display_welcome(self) -> None:
        """Print a welcome banner unique to this machine type."""

    @abstractmethod
    def get_machine_type(self) -> str:
        """Return the type label of this machine."""

    # ── Concrete shared methods ──────────────────────────────
    def load_product(self, product: Product) -> None:
        """Add or restock a product in the inventory."""
        if product.name in self._inventory:
            self._inventory[product.name].restock(product.quantity)
            print(f"  ✔ Restocked '{product.name}' (+{product.quantity})")
        else:
            if len(self._inventory) >= self.capacity:
                print(f"  ✘ Capacity full ({self.capacity} slots). Cannot add '{product.name}'.")
                return
            self._inventory[product.name] = product
            print(f"  ✔ Loaded '{product.name}' into slot.")

    def show_inventory(self) -> None:
        """Display all products in a formatted table."""
        print(f"\n{'─'*55}")
        print(f"  {self.get_machine_type()} │ {self.location} │ ID: {self.machine_id}")
        print(f"{'─'*55}")
        if not self._inventory:
            print("  (empty)")
        else:
            categories: dict[str, list[Product]] = {}
            for p in self._inventory.values():
                categories.setdefault(p.category, []).append(p)
            for cat, products in categories.items():
                print(f"\n  ▸ {cat.upper()}")
                for p in products:
                    print(f"    {p}")
        print(f"{'─'*55}")

    def insert_money(self, amount: float) -> None:
        """Simulate inserting money."""
        if amount <= 0:
            print("  ✘ Insert a positive amount.")
            return
        self._balance += amount
        print(f"  💵 Inserted Rp{amount:,.0f}  │  Balance: Rp{self._balance:,.0f}")

    def purchase(self, product_name: str) -> Optional[Product]:
        """Attempt to purchase a product by name."""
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
        log_entry = (f"[SOLD] {product.emoji} {product.name} "
                     f"@ Rp{product.price:,.0f}")
        self._transaction_log.append(log_entry)

        print(f"\n  ✅ Dispensing {product.emoji} {product.name} ...")
        time.sleep(0.4)
        if self._balance > 0:
            print(f"  💰 Change returned: Rp{self._balance:,.0f}")
            self._balance = 0
        return product

    def cancel_transaction(self) -> None:
        """Return inserted money and cancel."""
        if self._balance > 0:
            print(f"  ↩ Transaction cancelled. Returning Rp{self._balance:,.0f}")
            self._balance = 0
        else:
            print("  ↩ Nothing to cancel.")

    def show_revenue(self) -> None:
        """Print revenue and transaction history."""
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


# ─────────────────────────────────────────────────────────────
# SUBCLASS 1 — Snack Vending Machine (Inheritance)
# ─────────────────────────────────────────────────────────────
class SnackMachine(BaseVendingMachine):
    """Specialised machine for snacks and beverages."""

    # Class attribute specific to SnackMachine
    machine_type_label: str = "🍟 SNACK MACHINE"

    def __init__(self, machine_id: str, location: str):
        super().__init__(machine_id, location, capacity=12)
        self.has_cold_storage: bool = True

    def get_machine_type(self) -> str:
        return SnackMachine.machine_type_label

    def display_welcome(self) -> None:
        print("""
╔══════════════════════════════════╗
║   🍟  SNACK & DRINK STATION  🥤  ║
║   Grab a bite, anytime!          ║
╚══════════════════════════════════╝""")

    # Extra method unique to SnackMachine
    def check_cold_storage(self) -> None:
        status = "✅ Active" if self.has_cold_storage else "❌ Off"
        print(f"  ❄ Cold Storage: {status}")


# ─────────────────────────────────────────────────────────────
# SUBCLASS 2 — Electronics Vending Machine (Inheritance)
# ─────────────────────────────────────────────────────────────
class ElectronicsMachine(BaseVendingMachine):
    """Specialised machine for electronics and accessories."""

    machine_type_label: str = "💻 ELECTRONICS MACHINE"

    def __init__(self, machine_id: str, location: str):
        super().__init__(machine_id, location, capacity=8)
        self.warranty_days: int = 7

    def get_machine_type(self) -> str:
        return ElectronicsMachine.machine_type_label

    def display_welcome(self) -> None:
        print(f"""
╔══════════════════════════════════╗
║  💻  ELECTRONICS VENDING  🔌     ║
║  All items carry {self.warranty_days}-day warranty  ║
╚══════════════════════════════════╝""")

    def show_warranty(self) -> None:
        print(f"  🛡 All products come with a {self.warranty_days}-day warranty.")


# ─────────────────────────────────────────────────────────────
# INTERACTIVE DEMO
# ─────────────────────────────────────────────────────────────
def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\n  [Press ENTER to continue...] ")


def run_demo():
    clear()
    print("=" * 55)
    print("   PYTHON VENDING MACHINE — OOP DEMONSTRATION")
    print("=" * 55)
    print("\n  📦 Initialising machines...\n")
    time.sleep(0.5)

    # ── Instantiate objects ──────────────────────────────────
    snack_machine = SnackMachine(machine_id="VM-001", location="Lobby")
    elec_machine  = ElectronicsMachine(machine_id="VM-002", location="Airport")

    # ── Dataclass products ───────────────────────────────────
    snack_products = [
        Product("Lays Original",   12_000, "Chips",    "🥔", quantity=5),
        Product("Oreo Cookies",    15_000, "Biscuits", "🍪", quantity=3),
        Product("Aqua 600ml",       5_000, "Drinks",   "💧", quantity=8),
        Product("Teh Botol",        8_000, "Drinks",   "🍵", quantity=6),
        Product("KitKat Bar",      20_000, "Chocolate","🍫", quantity=4),
        Product("Pocari Sweat",    12_000, "Drinks",   "🥤", quantity=5),
    ]

    elec_products = [
        Product("USB-C Cable",    85_000,  "Cables",      "🔌", quantity=3),
        Product("Earphones",     150_000,  "Audio",       "🎧", quantity=2),
        Product("Power Bank",    350_000,  "Accessories", "🔋", quantity=2),
        Product("Phone Stand",    65_000,  "Accessories", "📱", quantity=4),
    ]

    # ── Load inventory ───────────────────────────────────────
    print("  Loading Snack Machine...")
    for p in snack_products:
        snack_machine.load_product(p)

    print("\n  Loading Electronics Machine...")
    for p in elec_products:
        elec_machine.load_product(p)

    pause()

    # ── Demo: Snack Machine ──────────────────────────────────
    clear()
    snack_machine.display_welcome()
    snack_machine.check_cold_storage()
    snack_machine.show_inventory()
    pause()

    print("\n  🛒 TRANSACTION 1 — Buy Lays Original")
    snack_machine.insert_money(10_000)
    snack_machine.insert_money(5_000)
    snack_machine.purchase("Lays Original")
    pause()

    print("\n  🛒 TRANSACTION 2 — Insufficient balance")
    snack_machine.insert_money(5_000)
    snack_machine.purchase("KitKat Bar")
    snack_machine.cancel_transaction()
    pause()

    print("\n  🛒 TRANSACTION 3 — Buy Teh Botol with change")
    snack_machine.insert_money(20_000)
    snack_machine.purchase("Teh Botol")
    pause()

    snack_machine.show_revenue()
    pause()

    # ── Demo: Electronics Machine ────────────────────────────
    clear()
    elec_machine.display_welcome()
    elec_machine.show_warranty()
    elec_machine.show_inventory()
    pause()

    print("\n  🛒 TRANSACTION — Buy Earphones")
    elec_machine.insert_money(200_000)
    elec_machine.purchase("Earphones")
    pause()

    print("\n  🛒 TRANSACTION — Product not found")
    elec_machine.insert_money(50_000)
    elec_machine.purchase("Keyboard")
    elec_machine.cancel_transaction()
    pause()

    elec_machine.show_revenue()
    pause()

    # ── Class method demo ────────────────────────────────────
    clear()
    print("\n  📊 CLASS-LEVEL INFORMATION")
    print(f"  {'─'*40}")
    print(f"  {BaseVendingMachine.get_company_info()}")
    print(f"  {'─'*40}")

    # ── Class & instance attribute comparison ────────────────
    print("\n  🔎 ATTRIBUTE INSPECTION")
    print(f"  {'─'*40}")
    print(f"  [Class attr]    company_name      = '{BaseVendingMachine.company_name}'")
    print(f"  [Class attr]    total_machines    = {BaseVendingMachine.total_machines_created}")
    print(f"  [Instance attr] snack location    = '{snack_machine.location}'")
    print(f"  [Instance attr] elec  location    = '{elec_machine.location}'")
    print(f"  [Instance attr] snack capacity    = {snack_machine.capacity}")
    print(f"  [Instance attr] elec  capacity    = {elec_machine.capacity}")
    print(f"  [Instance attr] snack cold_store  = {snack_machine.has_cold_storage}")
    print(f"  [Instance attr] elec  warranty    = {elec_machine.warranty_days} days")
    print(f"  {'─'*40}")

    # ── Inheritance chain ────────────────────────────────────
    print("\n  🧬 INHERITANCE CHAIN")
    print(f"  {'─'*40}")
    print(f"  SnackMachine     → {SnackMachine.__bases__[0].__name__}")
    print(f"  ElectronicsMachine → {ElectronicsMachine.__bases__[0].__name__}")
    print(f"  BaseVendingMachine → {BaseVendingMachine.__bases__[0].__name__}")
    print(f"  {'─'*40}")
    print(f"\n  is SnackMachine a BaseVendingMachine? "
          f"{isinstance(snack_machine, BaseVendingMachine)}")
    print(f"  is ElectronicsMachine a BaseVendingMachine? "
          f"{isinstance(elec_machine, BaseVendingMachine)}")

    # ── Dataclass features ───────────────────────────────────
    print("\n\n  📦 DATACLASS FEATURES")
    print(f"  {'─'*40}")
    sample = Product("Demo Item", 50_000, "Test", "🧪", quantity=2)
    print(f"  repr()  → {repr(sample)}")
    same    = Product("Demo Item", 50_000, "Test", "🧪", quantity=2)
    print(f"  eq()    → sample == same_product: {sample == same}")
    print(f"  {'─'*40}")

    print("\n\n  ✅ Demo complete. Thank you for using RkhVend Co.!\n")


# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    run_demo()