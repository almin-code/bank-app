from classes.account import Account


class SavingAccount(Account):
    def __init__(self, account_number, owner, balance, interest_rate):
        super().__init__(account_number, owner, balance)
        self.interest_rate = interest_rate
        self.withdrawal_count = 0

    def add_interest(self):
        self._balance += self.interest_rate * self.balance

    def withdraw(self, amount):
        if self.withdrawal_count >= 3:
            raise ValueError("You've reached the withdraw limits")
        else:
            super().withdraw(amount)
            self.withdrawal_count += 1
