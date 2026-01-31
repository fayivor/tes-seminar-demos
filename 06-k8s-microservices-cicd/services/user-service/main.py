"""
User Service — Manages user data (CRUD operations).
Part of the K8s microservices demo.
"""

from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

# In-memory store (replace with database in production)
users_db = [
    {"id": 1, "name": "Alice Johnson", "email": "alice@example.com", "role": "Cloud Engineer", "created_at": "2025-01-15"},
    {"id": 2, "name": "Bob Smith", "email": "bob@example.com", "role": "DevOps Engineer", "created_at": "2025-02-20"},
    {"id": 3, "name": "Carol Williams", "email": "carol@example.com", "role": "SRE", "created_at": "2025-03-10"},
]
next_id = 4


@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "user-service"})


@app.route("/users", methods=["GET"])
def list_users():
    return jsonify(users_db)


@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = next((u for u in users_db if u["id"] == user_id), None)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user)


@app.route("/users", methods=["POST"])
def create_user():
    global next_id
    data = request.json
    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "name and email required"}), 400

    user = {
        "id": next_id,
        "name": data["name"],
        "email": data["email"],
        "role": data.get("role", "Member"),
        "created_at": datetime.utcnow().strftime("%Y-%m-%d"),
    }
    next_id += 1
    users_db.append(user)
    return jsonify(user), 201


@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    global users_db
    users_db = [u for u in users_db if u["id"] != user_id]
    return jsonify({"deleted": user_id})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
