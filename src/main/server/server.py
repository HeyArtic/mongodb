from flask import Flask
from src.main.routes.delivery_routes import delivery_routes as delivery_routes_blueprint

app = Flask(__name__)

app.register_blueprint(delivery_routes_blueprint)