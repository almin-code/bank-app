from classes.client import Client
from classes.account import Account
from classes.checking_account import CheckingAccount
from classes.saving_account import SavingAccount
from db import Db
import re


def transaction(from_account, to_account, amount):
    from_account.withdraw(amount)
    to_account.deposit(amount)
    print("Transaction success...")


try:
    connection = Db()

except ValueError as e:
    print("Error: ", e)

choose_option = None
while choose_option is None:
    choose_option = input(
        "1. New Client\n"
        "2. Open Account\n"
        "3. Deposit\n"
        "4. Withdraw\n"
        "5. Transfer\n"
        "6. Account balance\n"
        "7. Transaction history\n"
        "0. Exit\n"
        ""
    )

    try:
        choose_option = int(choose_option)
    except:
        ValueError("Your option must be a number")
        choose_option = None

    if choose_option == 1:
        client_name = input("Enter client name: ")
        client_last_name = input("Enter client last name: ")
        client_jmbg = input("Enter client jmbg: ")
        new_client = Client(client_name, client_last_name, client_jmbg)

        create_client = connection.create_client(new_client)

    elif choose_option == 2:
        jmbg = input("Enter client's jmbg: ")
        find_client = connection.find_client(jmbg)

        if find_client:
            client_id = find_client["id"]

            account_type = 0
            account_type = input(
                "What's your account type\n" "1. Savings\n" "2. Checking\n"
            )
            try:
                account_type = int(account_type)

                if account_type == 1:
                    account_type = "savings"
                elif account_type == 2:
                    account_type = "checking"
                else:
                    print("Please enter 1 or 2")
            except:
                raise ValueError("Account type option must be 1 or 2")

            if account_type == "savings":
                max_rate = 9.999
                interest_rate = 0
                overdraft_limit = 0
                interest_rate = input("Enter interest rate for you savings account: ")
                if interest_rate > max_rate:
                    print(f"Maximum rate is {max_rate}")
                    interest_rate = max_rate

                try:
                    interest_rate = int(interest_rate)
                except:
                    raise ValueError(
                        "Interested rate must be a number, please try again"
                    )

            elif account_type == "checking":
                overdraft_limit = 0
                interest_rate = 0
                overdraft_limit = input("Enter overdraft limit for your account: ")

                try:
                    overdraft_limit = int(overdraft_limit)
                except:
                    raise ValueError("Overdraft limit must be a number")

            account_number = input("Enter account number: ")
            account_number_pattern = r"^\d{2}-\d{8}-\d{3}$"

            if not re.fullmatch(account_number_pattern, account_number):
                print("Invalid account number format")
                continue

            balance = 0
            create_account = connection.create_account(
                account_number,
                account_type,
                balance,
                interest_rate,
                overdraft_limit,
                client_id,
            )

        else:
            print("Client not found, try again")

    else:
        print("Your option must be a number")
