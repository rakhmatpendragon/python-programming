"""
vending/machines.py
===================
Concrete vending machine types.  Each subclass:
  • Inherits all behaviour from BaseVendingMachine
  • Implements the two abstract methods (display_welcome, get_machine_type)
  • Adds domain-specific class attributes and instance attributes
  • Can expose extra methods relevant only to that machine type

Adding a new machine type is as simple as adding a new class here.
"""

from .base import BaseVendingMachine


class SnackMachine(BaseVendingMachine):
    """
    Vending machine specialised for snacks and beverages.

    Extras over the base:
      • has_cold_storage instance attribute
      • check_cold_storage() convenience method
      • capacity fixed at 12 slots
    """

    # Class attribute specific to this subclass
    machine_type_label: str = "🍟 SNACK MACHINE"

    def __init__(self, machine_id: str, location: str) -> None:
        super().__init__(machine_id, location, capacity=12)
        # Instance attribute unique to SnackMachine
        self.has_cold_storage: bool = True

    # ── Abstract method implementations ───────────────────────

    def get_machine_type(self) -> str:
        return SnackMachine.machine_type_label

    def display_welcome(self) -> None:
        print("""
╔══════════════════════════════════╗
║   🍟  SNACK & DRINK STATION  🥤  ║
║   Grab a bite, anytime!          ║
╚══════════════════════════════════╝""")

    # ── SnackMachine-only method ──────────────────────────────

    def check_cold_storage(self) -> None:
        """Report whether cold storage is active."""
        status = "✅ Active" if self.has_cold_storage else "❌ Off"
        print(f"  ❄ Cold Storage: {status}")


class ElectronicsMachine(BaseVendingMachine):
    """
    Vending machine specialised for electronics and accessories.

    Extras over the base:
      • warranty_days instance attribute
      • show_warranty() convenience method
      • capacity fixed at 8 slots
    """

    # Class attribute specific to this subclass
    machine_type_label: str = "💻 ELECTRONICS MACHINE"

    def __init__(self, machine_id: str, location: str) -> None:
        super().__init__(machine_id, location, capacity=8)
        # Instance attribute unique to ElectronicsMachine
        self.warranty_days: int = 7

    # ── Abstract method implementations ───────────────────────

    def get_machine_type(self) -> str:
        return ElectronicsMachine.machine_type_label

    def display_welcome(self) -> None:
        print(f"""
╔══════════════════════════════════╗
║  💻  ELECTRONICS VENDING  🔌     ║
║  All items carry {self.warranty_days}-day warranty  ║
╚══════════════════════════════════╝""")

    # ── ElectronicsMachine-only method ────────────────────────

    def show_warranty(self) -> None:
        """Print the warranty policy for this machine."""
        print(f"  🛡 All products come with a {self.warranty_days}-day warranty.")
