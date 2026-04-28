from typing import Dict
from machines.base_machine import BaseMachine
from mixins.payment_mixin import PaymentMixin
from models.product import Product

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
    
    def add_products(self, product: Product):
        self.products[product.name] = product

    def select_product(self, product_name: str):
        if product_name not in self.products:
            print("❌  Product not found")
            return
        
        product = self.products[product_name]

        if product.stock <= 0:
            print("❌  Out of stock")
            return
        
        self.selected_product = product
        print(f"✅ Selected: {product.name} (Price: {product.price})")

    def insert_money(self, amount: int):
        self.balance += amount
        print(f"💰 Balance: {self.balance}")

    def dispense(self):
        if not self.selected_product:
            print("❌ No product selected")
            return
        
        product = self.selected_product

        if not self.validate_payment(self.balance, product.price):
            print("❌ Not enough balance")
            return
        
        product.stock -= 1
        self.balance -= product.price

        print(f"🎉 Dispensed: {product.name}")
        print(f"💸 Remaining balance: {self.balance}")

        self.selected_product = None