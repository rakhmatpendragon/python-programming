from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict


# =========================
# DATA CLASS (Product)
# =========================
@dataclass
class Product:
    name: str
    price: int
    stock: int


# =========================
# ABSTRACT BASE CLASS
# =========================
class BaseMachine(ABC):

    @abstractmethod
    def select_product(self, product_name: str):
        pass

    @abstractmethod
    def insert_money(self, amount: int):
        pass

    @abstractmethod
    def dispense(self):
        pass


# =========================
# MIXIN (Inheritance usage)
# =========================
class PaymentMixin:
    def validate_payment(self, balance, price):
        return balance >= price


# =========================
# MAIN VENDING MACHINE
# =========================
class VendingMachine(BaseMachine, PaymentMixin):

    # CLASS ATTRIBUTE
    total_machines = 0

    def __init__(self, machine_id: str):
        self.machine_id = machine_id

        # INSTANCE ATTRIBUTES
        self.products: Dict[str, Product] = {}
        self.balance = 0
        self.selected_product = None

        VendingMachine.total_machines += 1

    # CLASS METHOD
    @classmethod
    def get_total_machines(cls):
        return cls.total_machines

    # ADD PRODUCT
    def add_product(self, product: Product):
        self.products[product.name] = product

    # IMPLEMENT ABSTRACT METHODS
    def select_product(self, product_name: str):
        if product_name not in self.products:
            print("❌ Product not found")
            return

        product = self.products[product_name]

        if product.stock <= 0:
            print("❌ Out of stock")
            return

        self.selected_product = product
        print(f"✅ Selected: {product.name} (Price: {product.price})")

    def insert_money(self, amount: int):
        self.balance += amount
        print(f"💰 Current balance: {self.balance}")

    def dispense(self):
        if not self.selected_product:
            print("❌ No product selected")
            return

        product = self.selected_product

        if not self.validate_payment(self.balance, product.price):
            print("❌ Not enough balance")
            return

        # Process
        product.stock -= 1
        self.balance -= product.price

        print(f"🎉 Dispensed: {product.name}")
        print(f"💸 Remaining balance: {self.balance}")

        # Reset selection
        self.selected_product = None


# =========================
# DEMO USAGE
# =========================
if __name__ == "__main__":

    vm = VendingMachine("VM-01")

    # Add products
    vm.add_product(Product("Coke", 10, 5))
    vm.add_product(Product("Water", 5, 10))
    vm.add_product(Product("Snack", 8, 3))

    # Show class method usage
    print("Total machines:", VendingMachine.get_total_machines())

    # Simulate user
    vm.select_product("Coke")
    vm.insert_money(15)
    vm.dispense()