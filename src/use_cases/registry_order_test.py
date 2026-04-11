from src.use_cases.registry_order import RegistryOrder
from src.main.http_types.http_request import HttpRequest
import pytest

class TestOrderRepositoryMock:
    def __init__(self):
        self.insert_document_att = {}

    def insert_document(self, document: dict) -> None:
        self.insert_document_att['document'] = document

def test_registry():
        repo = TestOrderRepositoryMock()
        registry_order = RegistryOrder(repo)

        mock_registry = HttpRequest(
            body={
                "data": {
                    "name": "alisson",
                    "adress": "rua da casa",
                    "cupom": True,
                    "items": [
                        { "name": "pizza", "quantity": 10 },
                        { "name": "refrigerante", "quantity": 1 }

                    ]
                }
            }
        )

        response = registry_order.registry(mock_registry)

        print(response.body)
        print(response.status_code)
        print(repo.insert_document_att)

        

