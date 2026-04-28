"""
vending — Public API
====================
Import anything you need directly from the package:

    from vending import Product, SnackMachine, ElectronicsMachine
"""

from .models import Product
from .base import BaseVendingMachine
from .machines import SnackMachine, ElectronicsMachine

__all__ = [
    "Product",
    "BaseVendingMachine",
    "SnackMachine",
    "ElectronicsMachine",
]
