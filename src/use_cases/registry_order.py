from src.models.repositories.interfaces.orders_interface import Repositoryinterface
from src.main.http_types.http_request import HttpRequest
from src.main.http_types.http_response import HttpResponse
from src.validators.registry_order_validator import registry_order_validator
from src.errors.types.error_handler import error_handler

from datetime import datetime


class RegistryOrder:
    def __init__(self, orders_repository: Repositoryinterface) -> None:
        self.__orders_repository = orders_repository

    def registry(self, http_request: HttpRequest) -> HttpResponse:
        try:
            body = http_request.body
            self.__validate_body(body)
            new_order = self.__format_new_order(body)
            self.registry_order(new_order)

            return self.__format_response(1, True, 200)
        
        except Exception as e:
            return error_handler(e)
        
    def __validate_body(self, body: dict) -> None:
        registry_order_validator(body)

    def __format_new_order(self, body: dict) -> dict:
        new_order = body["data"]
        new_order = { **new_order, "created_at": datetime.now() }

        return new_order
    
    def registry_order(self, new_order: dict) -> None:
        self.__orders_repository.insert_document(new_order)

    def __format_response(self, count: int, registry: bool, status_code: int) -> dict:
        return HttpResponse(
            body={
                "data": {
                    "type": "Order",
                    "count": count,
                    "registry": registry       
                }
            }, 
            status_code=status_code
        )