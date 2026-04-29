from src.models.repositories.interfaces.orders_interface import Repositoryinterface
from src.main.http_types.http_request import HttpRequest
from src.main.http_types.http_response import HttpResponse
from src.errors.types.error_handler import error_handler
from src.errors.types.http_not_found import HttpNotFoundError

class RegistryFinder:
    def __init__(self, orders_repository: Repositoryinterface) -> None:
        self.__orders_repository = orders_repository
    
    def find(self, http_request: HttpRequest) -> HttpResponse:
        try: 
            order_id = http_request.path_params["order_id"]
            return self.__format_response(self.__search_order(order_id))
        except Exception as e:
            return error_handler(e)

    def __search_order(self, order_id: str) -> dict:
        order = self.__orders_repository.select_by_object_id(order_id)
        if not order: raise HttpNotFoundError("Order not found")
        return order
    
    def __format_response(self, order: dict) -> HttpResponse:
        order["_id"] = str(order["_id"])
        return HttpResponse(
            body={
                "data": {
                    "type": "Order",
                    "count": 1,
                    "attributes": order       
                }
            }, 
            status_code=200
        )