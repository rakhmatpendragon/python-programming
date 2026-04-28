"""
vending/models.py
=================
Data layer - pure dataclasses with no I/O side-effects.
Easy to serialise, mock, and unit-test in isolations.
"""

from dataclasses import dataclass, field


@dataclass
class Product:
    """
    Represent a single product slot in a vending machine.

    Dataclass benefits used here:
      • Auto-generated __init__, __repr__, __eq__
      • field(repr=False) hides sales_count from repr output
    """

    name: str
    price: float
    category: str
    emoji: str
    quantity: int = 0
    sales_count: int = field(default=0, repr=False)

    # ── Business logic ────────────────────────────────────────

    def is_available(self) -> bool:
        """True when at least one unit is in stock."""
        return self.quantity > 0
    
    def sell_one(self) -> None:
        """Decrement stock and increment sold counter."""
        if not self.is_available():
            raise ValueError(f"'{self.name}' is out of stock.")
        self.quantity -= 1
        self.sales_count += 1

    def restock(self, amount: int) -> None:
        """Add units to this product slot."""
        if amount <= 0:
            raise ValueError("Restock amount must be positive.")
        self.quantity += amount

    # ── Display ───────────────────────────────────────────────
    
    def __str__(self) -> str:
        status = f"{self.quantity} left" if self.is_available() else "OUT OF STOCK"
        return f"{self.emoji}  {self.name:<18} Rp{self.price:>9,.0f}  [{status}]"