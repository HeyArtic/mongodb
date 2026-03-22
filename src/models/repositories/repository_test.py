# from src.models.connection.connection_handler import DBConnectionHandler
from src.models.repositories.repository import Repository
import pytest

#db_connection_handler =  DBConnectionHandler()
#db_connection_handler.connect_to_db()
#conn = db_connection_handler.get_connection()

@pytest.mark.skip(reason="insert in database")
def test_insert_document():
    Repository(conn).insert_document({"name": "Gael Rocha Abreu", "age": 1, "adress": "Rua Domingos Tabajara" })

@pytest.mark.skip(reason="insert in database")
def test_insert_list_documents():
    Repository(conn).insert_list_documents([{"name": "Alisson Abreu"}, {"estadocivil": "solteiro"}])

@pytest.mark.skip(reason="insert in database")   
def test_select_many():
    response = Repository(conn).select_many({"estadocivil": "casado"})
    print()
    print(response)
    for doc in response:
        print(doc)
       
@pytest.mark.skip(reason="insert in database") 
def test_select_one():
    response = Repository(conn).select_many({"estadocivil": "casado"})
    print()
    print(response)

@pytest.mark.skip(reason="insert in database")
def test_select_many_with_proterties():
    response = Repository(conn).select_many_with_properties({"estadocivil": "casado"})
    print()
    print(response)
    for doc in response:
        print(doc)

@pytest.mark.skip(reason="insert in database")
def test_select_if_property_exists():
    response = Repository(conn).select_if_property_exists()
    print()
    print(response)
    for doc in response:
        print(doc)
        print()

@pytest.mark.skip(reason="insert in database")
def test_select_by_object_id():
    response = Repository(conn).select_by_object_id("69ae24b12457e6e7aff8a4b3")
    print(response)

@pytest.mark.skip(reason="insert in database")
def test_edit_registry():
    Repository(conn).edit_registry('Alisson Abreu')

@pytest.mark.skip(reason="insert in database")
def test_edit_registry_many():
    Repository(conn).edit_registry_many()

@pytest.mark.skip(reason="insert in database")
def test_edit_registry_with_increment():
    Repository(conn).edit_registry_with_increment('Alisson Abreu')

@pytest.mark.skip(reason="insert in database")
def test_delete_registry():
    Repository(conn).delete_registry()

@pytest.mark.skip(reason="insert in database")
def test_delete_registry_many():
    Repository(conn).delete_registry_many()
