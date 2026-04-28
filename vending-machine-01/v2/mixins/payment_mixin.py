class PaymentMixin:

    def validate_payment(self, balance, price):
        return balance >= price