import pymysql


class Db:
    def __init__(self):
        self.__conn = pymysql.connect(
            host="localhost", user="almin", password="almin123", database="bank_app"
        )
