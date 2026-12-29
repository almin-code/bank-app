import pymysql


class Db:
    def __init__(self):
        self.__conn = pymysql.connect(
            host="localhost",
            user="almin",
            password="almin123",
            database="bank_app",
            cursorclass=pymysql.cursors.DictCursor,
        )

    def create_client(self, new_client):
        cursor = self.__conn.cursor()
        cursor.execute(
            "INSERT INTO clients (name, last_name, jmbg) VALUES (%s, %s, %s)",
            (new_client.name, new_client.last_name, new_client.jmbg),
        )
        self.__conn.commit()
        print("Client created")

    def find_client(self, jmbg):
        cursor = self.__conn.cursor()
        cursor.execute("SELECT * FROM clients WHERE jmbg = %s", (jmbg))
        client = cursor.fetchone()
        if client:
            return client
        else:
            raise ValueError("Client not found")

    def create_account(
        self, account_number, type, balance, interest_rate, overdraft_limit, client_id
    ):
        cursor = self.__conn.cursor()
        cursor.execute(
            "INSERT INTO accounts (account_number, type, balance, interest_rate, overdraft_limit, client_id) VALUES (%s, %s, %s, %s, %s, %s)",
            (account_number, type, balance, interest_rate, overdraft_limit, client_id),
        )
        self.__conn.commit()
        print("Account created...")
