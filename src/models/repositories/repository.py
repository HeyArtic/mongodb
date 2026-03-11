from bson import ObjectId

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

    def select_many(self, doc_filter: dict) -> list:
        collection = self.__connection_handler.get_collection(self.__collection_name)
        return collection.find(doc_filter)

    def select_one(self, doc_filter: dict) -> dict:
        collection = self.__connection_handler.get_collection(self.__collection_name)
        return collection.find_one(doc_filter)

    def select_many_with_properties(self, doc_filter: dict) -> list:
        collection = self.__connection_handler.get_collection(self.__collection_name)
        return collection.find(
            doc_filter,
            { "_id": 0 }
        )

    def select_if_property_exists(self) -> dict:
        collection = self.__connection_handler.get_collection(self.__collection_name)
        return collection.find({"estadocivil": { "$exists": True } })

    def select_by_object_id(self, object_id: str) -> dict:
        collection = self.__connection_handler.get_collection(self.__collection_name)
        return collection.find_one({ "_id": ObjectId(object_id) })
