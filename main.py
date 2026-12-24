from classes.client import Client
from classes.account import Account
from classes.checking_account import CheckingAccount
from classes.saving_account import SavingAccount
from db import Db


def transaction(from_account, to_account, amount):
    from_account.withdraw(amount)
    to_account.deposit(amount)
    print("Transaction success...")


try:
    connection = Db()
    muha = Client("Almin", "Muhovic", "1234567891236")
    marko = Client("Marko", "Markovic", "2232547892345")
    # connection.create_client(marko)

    last_client = connection.find_client("2232547892345")
    transaction(marko, muha, 500)

except ValueError as e:
    print("Error: ", e)
