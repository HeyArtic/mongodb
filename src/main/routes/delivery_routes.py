from flask import Blueprint, request, jsonify
delivery_routes = Blueprint('delivery_routes', __name__)

@delivery_routes.route('/delivery/order', methods=['POST'])
def registry_order():
    print(request.json)
    return jsonify({"message": "Pedido registrado com sucesso!"}), 201
