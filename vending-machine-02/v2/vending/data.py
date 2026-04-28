"""
vending/data.py
===============
Seed catalogue - the default products loaded into each machine type.

Keeping fixture data here means:
  • main.py and tests both import from one source of truth
  • Swapping to a DB or JSON file later only changes this module
"""

from .models import Product


def snack_catalogue() -> list[Product]:
    """Return the default products list for a SnackMachine"""
    return [
        Product("Lays Original",  12_000, "Chips",     "🥔", quantity=5),
        Product("Oreo Cookies",   15_000, "Biscuits",  "🍪", quantity=3),
        Product("Aqua 600ml",      5_000, "Drinks",    "💧", quantity=8),
        Product("Teh Botol",       8_000, "Drinks",    "🍵", quantity=6),
        Product("KitKat Bar",     20_000, "Chocolate", "🍫", quantity=4),
        Product("Pocari Sweat",   12_000, "Drinks",    "🥤", quantity=5),
    ]


def electronics_catalogue() -> list[Product]:
    """Return the default product list for an ElectronicsMachine."""
    return [
        Product("USB-C Cable",  85_000, "Cables",      "🔌", quantity=3),
        Product("Earphones",   150_000, "Audio",       "🎧", quantity=2),
        Product("Power Bank",  350_000, "Accessories", "🔋", quantity=2),
        Product("Phone Stand",  65_000, "Accessories", "📱", quantity=4),
    ]