from classes.client import Client
from classes.account import Account
from classes.checking_account import CheckingAccount
from classes.saving_account import SavingAccount
from db import Db


def transaction(from_account, to_account, amount):
    from_account.withdraw(amount)
    to_account.deposit(amount)


try:
    connection = Db()
    print(connection)

except ValueError as e:
    print("Error: ", e)
