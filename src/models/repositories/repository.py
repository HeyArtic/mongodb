from bson import ObjectId
from src.models.repositories.interfaces.orders_interface import Repositoryinterface

class Repository(Repositoryinterface):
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

    def edit_registry(self, order_id: str, update_fields: dict) -> None:
        collection = self.__connection_handler.get_collection(self.__collection_name)
        collection.update_one(
            { "_id": ObjectId(order_id) },
            { "$set": update_fields }
        )

    def edit_registry_many(self) -> None:
        collection = self.__connection_handler.get_collection(self.__collection_name)
        collection.update_many(
            { "adress": { "$exists": True} },
            { "$set": { "adress": "Rua Amanda de Souza" } }
        )

    def edit_registry_with_increment(self, filter: str) -> None:
        collection = self.__connection_handler.get_collection(self.__collection_name)
        collection.update_one(
            { "name": filter },
            { "$inc": { "age": 20 } }
        )

    def delete_registry(self) -> None:
        collection = self.__connection_handler.get_collection(self.__collection_name)
        collection.delete_one({ "_id": ObjectId('69b0d0902524f7e3141a7892') })

    def delete_registry_many(self) -> None:
        collection = self.__connection_handler.get_collection(self.__collection_name)
        collection.delete_many({ "adress": { "$exists" : True } })