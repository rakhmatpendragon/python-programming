from abc import ABC, abstractmethod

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