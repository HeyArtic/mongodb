from flask import Blueprint, request, jsonify
from src.main.http_types.http_request import HttpRequest
from src.main.http_types.http_response import HttpResponse


delivery_routes = Blueprint('delivery_routes', __name__)

@delivery_routes.route('/delivery/order', methods=['POST'])
def registry_order():
    print(request.json)
    http_request = HttpRequest(body=request.json)
    http_response = HttpResponse(body=http_request.body, status_code=200)
    return jsonify(http_response.body), http_response.status_code
