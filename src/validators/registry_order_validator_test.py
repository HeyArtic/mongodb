from src.validators.registry_order_validator import registry_order_validator
import pytest

def test_registry_order_validator():
    body = {
        "data": {
            "name": "alisson",
            "adress": "rua da casa",
            "cupom": True,
            "items": [
                { "item": "pizza", "quantidade": 10 },
                { "item": "refrigerante", "quantidade": 1 }

    ]
  }
}
    registry_order_validator(body)

def test_registry_order_validator_with_errors():
    body_with_error = {
            "data": {
                "name": "alisson",
                "adress": "rua da casa",
                "cupom": "error",
                "items": [
                    { "item": "pizza", "quantidade": 10 },
                    { "item": "refrigerante", "quantidade": 1 }

            ]
        }
    }   
    with pytest.raises(Exception):
        registry_order_validator(body_with_error)