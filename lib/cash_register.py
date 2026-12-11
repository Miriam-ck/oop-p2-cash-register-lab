#!/usr/bin/env python3

class CashRegister:
    """Simulates a cash register for an e-commerce site."""

    def __init__(self, discount=0):
        self._discount = 0        # safe default if the input is invalid
        self.discount = discount  # runs the validation below
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        # Only whole numbers from 0 to 100 are allowed
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        """Add an item to the register and record the transaction."""
        self.total += price * quantity
        self.items.extend([item] * quantity)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        """Take the percentage discount off the total and report it."""
        if not self.discount or not self.previous_transactions:
            print("There is no discount to apply.")
            return
        self.total -= self.total * self.discount / 100
        # Show whole amounts as 800 rather than 800.0
        if self.total == int(self.total):
            self.total = int(self.total)
        print(f"After the discount, the total comes to ${self.total}.")

    def void_last_transaction(self):
        """Undo the most recent add_item call."""
        if not self.previous_transactions:
            print("There is no transaction to void.")
            return
        last = self.previous_transactions.pop()
        self.total -= last["price"] * last["quantity"]
        # Remove that transaction's units from the end of the list
        self.items = self.items[:len(self.items) - last["quantity"]]
