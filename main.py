from classes.client import Client
from classes.account import Account

try:
    user = Client("Almin", "Muhovic", "1234567891232")
    print("User created...")
    account = Account(1, user, 0)
    print("Account created...")
    account.deposit(500)
    print("Amount added...")
    account.withdraw(300)
    print("Amount withdraw...")
except ValueError as e:
    print("Error: ", e)
