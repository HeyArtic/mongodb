from src.models.connection.connection_handler import DBConnectionHandler
from src.models.repositories.repository import Repository
import pytest

db_connection_handler =  DBConnectionHandler()
db_connection_handler.connect_to_db()
conn = db_connection_handler.get_connection()

@pytest.mark.skip(reason="insert in database")
def test_insert_document():
    Repository(conn).insert_document({"name": "Alisson Abreu"})

@pytest.mark.skip(reason="insert in database")
def test_insert_list_documents():
    Repository(conn).insert_list_documents([{"name": "Alisson Abreu"}, {"estadocivil": "casado"}])
    