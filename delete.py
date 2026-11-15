from flask import Blueprint, request, jsonify
from routes import routes

bp = Blueprint("delete", __name__)

@bp.route("/api/v1/routes/<route_number>", methods=["DELETE"])
def delete_route(route_number):
    for index, route in enumerate(routes):
        if route["route_number"] == route_number:
            routes.pop(index)
            return jsonify({"message": f"Route {route_number} deleted"}), 200

    return jsonify({"error": "Route not found"}), 404