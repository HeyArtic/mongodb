from abc import ABC, abstractmethod

class Repositoryinterface(ABC):
    @abstractmethod
    def insert_document(self, document: dict) -> None:
        pass
    
    @abstractmethod
    def insert_list_documents(self, documents: list) -> None:
        pass

    @abstractmethod
    def select_many(self, doc_filter: dict) -> list:
        pass
    
    @abstractmethod
    def select_one(self, doc_filter: dict) -> dict:
        pass

    @abstractmethod
    def select_many_with_properties(self, doc_filter: dict) -> list:
        pass

    @abstractmethod
    def select_if_property_exists(self) -> dict:
        pass

    @abstractmethod
    def select_by_object_id(self, object_id: str) -> dict:
        pass

    @abstractmethod
    def edit_registry(self, order_id: str, update_fields: dict) -> None:
        pass

    @abstractmethod
    def edit_registry_many(self) -> None:
        pass
 
    @abstractmethod
    def edit_registry_with_increment(self, filter: str) -> None:
        pass

    @abstractmethod
    def delete_registry(self) -> None:
        pass

    @abstractmethod
    def delete_registry_many(self) -> None:
        pass
