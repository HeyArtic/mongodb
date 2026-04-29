from src.use_cases.registry_update import RegistryUpdater
from src.models.repositories.repository import Repository
from src.models.connection.connection_handler import db_connection_handler

def registry_updater_composer():
    repo = Repository(db_connection_handler.get_connection())
    return RegistryUpdater(repo)