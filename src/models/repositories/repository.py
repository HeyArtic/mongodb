class Repository:
    def __init__(self, connection_handler):
        self.__connection_handler = connection_handler
        self.__collection_name = "orders"

    def insert_document(self, document: dict) -> None:
        collection = self.__connection_handler.get_collection(self.__collection_name)
        collection.insert_one(document)

    def insert_list_documents(self, documents: list) -> None:
        collection = self.__connection_handler.get_collection(self.__collection_name)
        collection.insert_many(documents)

