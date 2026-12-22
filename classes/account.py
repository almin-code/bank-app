class Account:
    def __init__(self, account_number, owner, balance):
        self.account_number = account_number
        self.owner = owner
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be more than 0")
        else:
            self.__balance += amount
            

    def withdraw(self, amount):
        if amount > self.__balance or amount <= 0:
            raise ValueError("Invalid amount, try again")
        else:
            self.__balance -= amount
