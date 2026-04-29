from cerberus import Validator
from src.errors.types.http_unprocessable_entity import HttpUnProcessableEntityError

def registry_updater_validator(body: any):
    body_validator = Validator({
        "data":  {
            "type": "dict",
            "schema": {
                "name": { "type": "string"},
                "adress": { "type": "string"},
                "cupom": { "type": "boolean"},
            }
        }
    }
)

    response = body_validator.validate(body)
    if response is False:
        raise HttpUnProcessableEntityError(body_validator.errors)