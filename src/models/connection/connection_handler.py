from pymongo import MongoClient

class DBConnectionHandler:
    def __init__(self):
        self.__connection_string = "mongodb://localhost:27017"
        self.__database_name = "teste"
        self.__client = None
        self.__conn = None

    def connect_to_db(self):
        if self.__client is None:
            self.__client = MongoClient(self.__connection_string)
            self.__conn = self.__client[self.__database_name]

    def get_connection(self):
        return self.__conn
    
db_connection_handler = DBConnectionHandler()