"""
API Gateway — Entry point for the microservices architecture.
Routes requests to backend services and aggregates responses.
"""

from flask import Flask, jsonify, request
import httpx
import os

app = Flask(__name__)

# Service URLs (overridden by K8s service discovery)
USER_SERVICE = os.environ.get("USER_SERVICE_URL", "http://user-service:5001")
ORDER_SERVICE = os.environ.get("ORDER_SERVICE_URL", "http://order-service:5002")


@app.route("/")
def index():
    return jsonify({
        "service": "api-gateway",
        "version": "1.0.0",
        "endpoints": [
            "GET  /                  - This info",
            "GET  /health            - Health check",
            "GET  /api/users         - List users",
            "GET  /api/users/<id>    - Get user by ID",
            "POST /api/users         - Create user",
            "GET  /api/orders        - List orders",
            "POST /api/orders        - Create order",
            "GET  /api/dashboard     - Aggregated dashboard",
        ]
    })


@app.route("/health")
def health():
    """Health check — also checks downstream services."""
    checks = {"api-gateway": "healthy"}

    for name, url in [("user-service", USER_SERVICE), ("order-service", ORDER_SERVICE)]:
        try:
            r = httpx.get(f"{url}/health", timeout=3)
            checks[name] = "healthy" if r.status_code == 200 else "unhealthy"
        except Exception:
            checks[name] = "unreachable"

    overall = "healthy" if all(v == "healthy" for v in checks.values()) else "degraded"
    return jsonify({"status": overall, "checks": checks})


@app.route("/api/users", methods=["GET"])
def list_users():
    try:
        r = httpx.get(f"{USER_SERVICE}/users", timeout=5)
        return jsonify(r.json()), r.status_code
    except Exception as e:
        return jsonify({"error": f"User service unavailable: {e}"}), 503


@app.route("/api/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    try:
        r = httpx.get(f"{USER_SERVICE}/users/{user_id}", timeout=5)
        return jsonify(r.json()), r.status_code
    except Exception as e:
        return jsonify({"error": f"User service unavailable: {e}"}), 503


@app.route("/api/users", methods=["POST"])
def create_user():
    try:
        r = httpx.post(f"{USER_SERVICE}/users", json=request.json, timeout=5)
        return jsonify(r.json()), r.status_code
    except Exception as e:
        return jsonify({"error": f"User service unavailable: {e}"}), 503


@app.route("/api/orders", methods=["GET"])
def list_orders():
    try:
        r = httpx.get(f"{ORDER_SERVICE}/orders", timeout=5)
        return jsonify(r.json()), r.status_code
    except Exception as e:
        return jsonify({"error": f"Order service unavailable: {e}"}), 503


@app.route("/api/orders", methods=["POST"])
def create_order():
    try:
        r = httpx.post(f"{ORDER_SERVICE}/orders", json=request.json, timeout=5)
        return jsonify(r.json()), r.status_code
    except Exception as e:
        return jsonify({"error": f"Order service unavailable: {e}"}), 503


@app.route("/api/dashboard")
def dashboard():
    """Aggregate data from all services."""
    data = {"users": [], "orders": [], "errors": []}

    try:
        r = httpx.get(f"{USER_SERVICE}/users", timeout=5)
        data["users"] = r.json()
    except Exception as e:
        data["errors"].append(f"User service: {e}")

    try:
        r = httpx.get(f"{ORDER_SERVICE}/orders", timeout=5)
        data["orders"] = r.json()
    except Exception as e:
        data["errors"].append(f"Order service: {e}")

    data["summary"] = {
        "total_users": len(data["users"]),
        "total_orders": len(data["orders"]),
    }

    return jsonify(data)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
