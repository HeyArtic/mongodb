from src.use_cases.registry_order import RegistryOrder
from src.models.repositories.repository import Repository
from src.models.connection.connection_handler import db_connection_handler

def registry_order_composer():
    repo = Repository(db_connection_handler.get_connection())
    return RegistryOrder(repo)