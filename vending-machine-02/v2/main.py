"""
main.py
=======
Entry point for the interactive vending machine demo.
Imports only from the `vending` package — no internal details leak here.

Run:  python main.py
"""

import os
import time

from vending import SnackMachine, ElectronicsMachine
from vending.base import BaseVendingMachine
from vending.data import snack_catalogue, electronics_catalogue
from vending.models import Product


# ── UI helpers ────────────────────────────────────────────────

def clear() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def pause() -> None:
    input("\n  [Press ENTER to continue...] ")


# ── Demo sections ─────────────────────────────────────────────

def demo_snack_machine(machine: SnackMachine) -> None:
    clear()
    machine.display_welcome()
    machine.check_cold_storage()
    machine.show_inventory()
    pause()

    print("\n  🛒 TRANSACTION 1 — Buy Lays Original")
    machine.insert_money(10_000)
    machine.insert_money(5_000)
    machine.purchase("Lays Original")
    pause()

    print("\n  🛒 TRANSACTION 2 — Insufficient balance")
    machine.insert_money(5_000)
    machine.purchase("KitKat Bar")
    machine.cancel_transaction()
    pause()

    print("\n  🛒 TRANSACTION 3 — Buy Teh Botol with change")
    machine.insert_money(20_000)
    machine.purchase("Teh Botol")
    pause()

    machine.show_revenue()
    pause()


def demo_electronics_machine(machine: ElectronicsMachine) -> None:
    clear()
    machine.display_welcome()
    machine.show_warranty()
    machine.show_inventory()
    pause()

    print("\n  🛒 TRANSACTION — Buy Earphones")
    machine.insert_money(200_000)
    machine.purchase("Earphones")
    pause()

    print("\n  🛒 TRANSACTION — Product not found")
    machine.insert_money(50_000)
    machine.purchase("Keyboard")
    machine.cancel_transaction()
    pause()

    machine.show_revenue()
    pause()


def demo_oop_introspection(
    snack: SnackMachine, elec: ElectronicsMachine
) -> None:
    clear()
    print("\n  📊 CLASS-LEVEL INFORMATION")
    print(f"  {'─'*40}")
    print(f"  {BaseVendingMachine.get_company_info()}")
    print(f"  {'─'*40}")

    print("\n  🔎 ATTRIBUTE INSPECTION")
    print(f"  {'─'*40}")
    print(f"  [Class attr]    company_name      = '{BaseVendingMachine.company_name}'")
    print(f"  [Class attr]    total_machines    = {BaseVendingMachine.total_machines_created}")
    print(f"  [Instance attr] snack location    = '{snack.location}'")
    print(f"  [Instance attr] elec  location    = '{elec.location}'")
    print(f"  [Instance attr] snack capacity    = {snack.capacity}")
    print(f"  [Instance attr] elec  capacity    = {elec.capacity}")
    print(f"  [Instance attr] snack cold_store  = {snack.has_cold_storage}")
    print(f"  [Instance attr] elec  warranty    = {elec.warranty_days} days")
    print(f"  {'─'*40}")

    print("\n  🧬 INHERITANCE CHAIN")
    print(f"  {'─'*40}")
    print(f"  SnackMachine       → {SnackMachine.__bases__[0].__name__}")
    print(f"  ElectronicsMachine → {ElectronicsMachine.__bases__[0].__name__}")
    print(f"  BaseVendingMachine → {BaseVendingMachine.__bases__[0].__name__}")
    print(f"  {'─'*40}")
    print(f"\n  isinstance(snack, BaseVendingMachine)? {isinstance(snack, BaseVendingMachine)}")
    print(f"  isinstance(elec,  BaseVendingMachine)? {isinstance(elec,  BaseVendingMachine)}")

    print("\n\n  📦 DATACLASS FEATURES")
    print(f"  {'─'*40}")
    sample = Product("Demo Item", 50_000, "Test", "🧪", quantity=2)
    twin   = Product("Demo Item", 50_000, "Test", "🧪", quantity=2)
    print(f"  repr() → {repr(sample)}")
    print(f"  eq()   → sample == twin: {sample == twin}")
    print(f"  {'─'*40}")

    print("\n\n  ✅ Demo complete. Thank you for using RkhVend Co.!\n")


# ── Main ──────────────────────────────────────────────────────

def main() -> None:
    clear()
    print("=" * 55)
    print("   PYTHON VENDING MACHINE — OOP DEMONSTRATION")
    print("=" * 55)
    print("\n  📦 Initialising machines...\n")
    time.sleep(0.5)

    # Instantiate concrete machine objects
    snack_machine = SnackMachine(machine_id="VM-001", location="Lobby")
    elec_machine  = ElectronicsMachine(machine_id="VM-002", location="Airport")

    # Load from the central catalogue (vending/data.py)
    print("  Loading Snack Machine...")
    for product in snack_catalogue():
        snack_machine.load_product(product)

    print("\n  Loading Electronics Machine...")
    for product in electronics_catalogue():
        elec_machine.load_product(product)

    pause()

    demo_snack_machine(snack_machine)
    demo_electronics_machine(elec_machine)
    demo_oop_introspection(snack_machine, elec_machine)


if __name__ == "__main__":
    main()
