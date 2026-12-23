from classes.account import Account


class CheckingAccount(Account):
    def __init__(self, account_number, owner, balance, overdraft_limit):
        super().__init__(account_number, owner, balance)
        self.overdraft_limit = overdraft_limit

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be more than 0")
        elif self._balance - amount < -self.overdraft_limit:
            raise ValueError("You've reached the limit")
        else:
            self._balance -= amount
