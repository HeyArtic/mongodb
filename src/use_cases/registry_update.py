from src.models.repositories.interfaces.orders_interface import Repositoryinterface
from src.main.http_types.http_request import HttpRequest
from src.main.http_types.http_response import HttpResponse
from src.errors.types.error_handler import error_handler

class RegistryUpdater:
    def __init__(self, orders_repository: Repositoryinterface) -> None:
        self.__orders_repository = orders_repository

    def update(self, http_request: HttpRequest) -> HttpResponse:
        try:
            order_id = http_request.path_params["order_id"]
            body = http_request.body
            self.__validate_body(body)
            self.__update_order(order_id, body)
            return self.__format_response(order_id)
        except Exception as e:
            return error_handler(e)

    def __validate_body(self, body: dict) -> None:
        pass

    def __update_order(self, order_id: str, body: dict) -> None:
        self.__orders_repository.edit_registry(order_id, update_fields=body["data"])

    def __format_response(self, order_id: str) -> HttpResponse:
        return HttpResponse(
            body={
                "data": {
                    "order_id": order_id,
                    "type": "Order",
                    "count": 1,
                }

            },
            status_code=200
        )