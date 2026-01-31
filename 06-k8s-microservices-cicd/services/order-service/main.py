"""
Order Service — Manages orders (CRUD operations).
Part of the K8s microservices demo.
"""

from flask import Flask, jsonify, request
from datetime import datetime
import random

app = Flask(__name__)

# In-memory store
orders_db = [
    {"id": 1, "user_id": 1, "product": "Cloud Engineer Bootcamp", "amount": 2999.00, "status": "completed", "created_at": "2025-01-20"},
    {"id": 2, "user_id": 2, "product": "DevOps Accelerator", "amount": 3499.00, "status": "active", "created_at": "2025-02-25"},
    {"id": 3, "user_id": 3, "product": "GenAI Engineering Path", "amount": 2499.00, "status": "active", "created_at": "2025-03-15"},
]
next_id = 4


@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "order-service"})


@app.route("/orders", methods=["GET"])
def list_orders():
    return jsonify(orders_db)


@app.route("/orders/<int:order_id>", methods=["GET"])
def get_order(order_id):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    if not order:
        return jsonify({"error": "Order not found"}), 404
    return jsonify(order)


@app.route("/orders", methods=["POST"])
def create_order():
    global next_id
    data = request.json
    if not data or "user_id" not in data or "product" not in data:
        return jsonify({"error": "user_id and product required"}), 400

    order = {
        "id": next_id,
        "user_id": data["user_id"],
        "product": data["product"],
        "amount": data.get("amount", 0),
        "status": "pending",
        "created_at": datetime.utcnow().strftime("%Y-%m-%d"),
    }
    next_id += 1
    orders_db.append(order)
    return jsonify(order), 201


@app.route("/orders/<int:order_id>", methods=["DELETE"])
def delete_order(order_id):
    global orders_db
    orders_db = [o for o in orders_db if o["id"] != order_id]
    return jsonify({"deleted": order_id})


@app.route("/orders/stats")
def order_stats():
    total_revenue = sum(o["amount"] for o in orders_db)
    return jsonify({
        "total_orders": len(orders_db),
        "total_revenue": total_revenue,
        "active_orders": sum(1 for o in orders_db if o["status"] == "active"),
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
