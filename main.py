from classes.client import Client
from classes.account import Account
from classes.checking_account import CheckingAccount
from classes.saving_account import SavingAccount

def transaction(from_account, to_account, amount):
    from_account.withdraw(amount)
    to_account.deposit(amount)

try:
    almin = Client("Almin", "Muhovic", "1234567891232")
    almin_account = Account(1, almin, 1000)
    marko = Client("Marko", "Markovic", "1234567891537")
    marko_account = Account(2, marko, 2000)
    print("User created...")

    transaction(almin_account, marko_account, 5000)

except ValueError as e:
    print("Error: ", e)


print(almin_account.balance)
print(marko_account.balance)