from machines.vending_machine import VendingMachine
from models.product import Product

def main():
    vm = VendingMachine("VM-01")

    vm.add_products(Product("Coke", 10, 5))
    vm.add_products(Product("Water", 5, 10))
    vm.add_products(Product("Snack", 8, 3))

    print("Total machines:", VendingMachine.get_total_machines())

    # Simulation
    vm.select_product("Coke")
    vm.insert_money(15)
    vm.dispense()

if __name__ == "__main__":
    main()