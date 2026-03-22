from src.models.repositories.repository import Repository
import pytest

class CollectionMock:
    def __init__(self):
        self.insert_one_attribute = {}
        self.find_attributes = {}
        self.update_one_attributes = {}

    def insert_one(self, input_data: any):
        self.insert_one_attribute["dict"] = input_data

    def find(self, *args):
        self.find_attributes["args"] = args

    def update_one(self, *args):
        self.update_one_attributes["args"] = args

class DbConnectionMock:
    def __init__(self, collection):
        self.collection = collection
        self.get_collection_attribute = {}

    def get_collection(self, collection_name):
        self.get_collection_attribute["name"] = collection_name
        return self.collection
    
def test_insert_document():
    collection = CollectionMock()
    db_connection = DbConnectionMock(collection)
    Repository(db_connection).insert_document({"name": "Gael Rocha Abreu", "age": 1, "adress": "Rua Domingos Tabajara" })
    assert(collection.insert_one_attribute["dict"] == {"name": "Gael Rocha Abreu", "age": 1, "adress": "Rua Domingos Tabajara" })
    print(collection.insert_one_attribute)

def test_select_many_with_proterties():
    collection = CollectionMock()
    db_connection = DbConnectionMock(collection)
    Repository(db_connection).select_many_with_properties({"estadocivil": "casado"})

    print(collection.find_attributes)
    assert collection.find_attributes["args"][1] == { "_id": 0}

def test_edit_registry():
    collection = CollectionMock()
    db_connection = DbConnectionMock(collection)
    Repository(db_connection).edit_registry('Alisson Abreu')
    print(collection.update_one_attributes)
    assert collection.update_one_attributes["args"][0] == { "name": 'Alisson Abreu' }
