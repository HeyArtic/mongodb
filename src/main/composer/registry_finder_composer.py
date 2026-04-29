from src.models.repositories.repository import Repository
from src.models.connection.connection_handler import db_connection_handler
from src.use_cases.registry_finder import RegistryFinder

def registry_finder_composer():
    repo = Repository(db_connection_handler.get_connection())
    return RegistryFinder(repo)