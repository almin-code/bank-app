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
    # muha = Client("Almin", "Muhovic", "1234567891236")
    # connection.create_client(muha)

    # connection.find_client("1234567891236")

    client_data = connection.find_client("1234567891236")
    client_id = client_data["id"]
    new_account = connection.create_account("12-45237594-262", 0, client_id)

except ValueError as e:
    print("Error: ", e)
