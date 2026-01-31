"""
DevOps AI Dashboard - Real-time Monitoring with AI Anomaly Detection
Technology Excellence Services - Seminar Demo Project 04

A Flask-based monitoring dashboard that simulates production metrics
and uses statistical anomaly detection to flag issues automatically.
"""

from flask import Flask, render_template, jsonify
import random
import math
import time
from datetime import datetime, timedelta
from collections import deque

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Simulated metrics store (in-memory, last 60 data points per metric)
# ---------------------------------------------------------------------------
HISTORY_SIZE = 60
metrics_history = {
    "cpu_usage": deque(maxlen=HISTORY_SIZE),
    "memory_usage": deque(maxlen=HISTORY_SIZE),
    "request_rate": deque(maxlen=HISTORY_SIZE),
    "error_rate": deque(maxlen=HISTORY_SIZE),
    "response_time_ms": deque(maxlen=HISTORY_SIZE),
    "disk_io_mbps": deque(maxlen=HISTORY_SIZE),
}

# Track anomalies
anomaly_log = deque(maxlen=100)

# Simulated services
SERVICES = [
    {"name": "api-gateway", "status": "healthy", "uptime": "99.97%", "instances": 3},
    {"name": "auth-service", "status": "healthy", "uptime": "99.99%", "instances": 2},
    {"name": "user-service", "status": "healthy", "uptime": "99.95%", "instances": 2},
    {"name": "payment-service", "status": "degraded", "uptime": "98.50%", "instances": 2},
    {"name": "notification-svc", "status": "healthy", "uptime": "99.90%", "instances": 1},
    {"name": "search-service", "status": "healthy", "uptime": "99.85%", "instances": 3},
]

# ---------------------------------------------------------------------------
# Metric Simulation Engine
# ---------------------------------------------------------------------------
start_time = time.time()


def generate_metric(name: str) -> float:
    """Generate a realistic metric value with occasional anomalies."""
    t = time.time() - start_time

    # Base patterns with sinusoidal variation (simulates daily traffic)
    base_patterns = {
        "cpu_usage": 45 + 15 * math.sin(t / 30) + random.gauss(0, 3),
        "memory_usage": 62 + 8 * math.sin(t / 45) + random.gauss(0, 2),
        "request_rate": 1200 + 400 * math.sin(t / 20) + random.gauss(0, 50),
        "error_rate": max(0, 0.5 + 0.3 * math.sin(t / 25) + random.gauss(0, 0.2)),
        "response_time_ms": 120 + 30 * math.sin(t / 35) + random.gauss(0, 10),
        "disk_io_mbps": 85 + 25 * math.sin(t / 40) + random.gauss(0, 5),
    }

    value = base_patterns.get(name, 50)

    # Inject anomalies ~5% of the time
    if random.random() < 0.05:
        spike = random.choice([1.8, 2.2, 2.5, 0.2, 0.3])
        value *= spike

    return round(max(0, value), 2)


# ---------------------------------------------------------------------------
# AI Anomaly Detection (Z-Score based)
# ---------------------------------------------------------------------------
def detect_anomaly(name: str, value: float) -> dict | None:
    """Simple statistical anomaly detection using Z-score."""
    history = list(metrics_history[name])
    if len(history) < 10:
        return None

    values = [h["value"] for h in history]
    mean = sum(values) / len(values)
    variance = sum((v - mean) ** 2 for v in values) / len(values)
    std_dev = max(variance ** 0.5, 0.001)  # avoid division by zero

    z_score = abs(value - mean) / std_dev

    if z_score > 2.5:
        severity = "critical" if z_score > 3.5 else "warning"
        direction = "spike" if value > mean else "drop"

        anomaly = {
            "metric": name,
            "value": value,
            "mean": round(mean, 2),
            "z_score": round(z_score, 2),
            "severity": severity,
            "direction": direction,
            "timestamp": datetime.utcnow().isoformat(),
            "message": f"Anomaly detected: {name} {direction} to {value:.1f} "
                       f"(mean: {mean:.1f}, z-score: {z_score:.1f})"
        }
        anomaly_log.appendleft(anomaly)
        return anomaly

    return None


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
@app.route("/")
def dashboard():
    """Render the main dashboard."""
    return render_template("dashboard.html")


@app.route("/api/metrics")
def get_metrics():
    """Generate and return current metrics with anomaly detection."""
    current = {}
    anomalies = []

    for name in metrics_history:
        value = generate_metric(name)
        timestamp = datetime.utcnow().isoformat()

        data_point = {"value": value, "timestamp": timestamp}
        metrics_history[name].append(data_point)

        current[name] = value

        # Run anomaly detection
        anomaly = detect_anomaly(name, value)
        if anomaly:
            anomalies.append(anomaly)

    return jsonify({
        "metrics": current,
        "anomalies": anomalies,
        "timestamp": datetime.utcnow().isoformat(),
    })


@app.route("/api/metrics/history")
def get_history():
    """Return historical metric data for charts."""
    history = {}
    for name, data in metrics_history.items():
        history[name] = list(data)
    return jsonify(history)


@app.route("/api/services")
def get_services():
    """Return service health status (with random fluctuation)."""
    services = []
    for svc in SERVICES:
        s = dict(svc)
        # Randomly degrade a service occasionally
        if random.random() < 0.03 and s["status"] == "healthy":
            s["status"] = "degraded"
        elif random.random() < 0.01:
            s["status"] = "down"
        services.append(s)
    return jsonify(services)


@app.route("/api/anomalies")
def get_anomalies():
    """Return recent anomaly log."""
    return jsonify(list(anomaly_log)[:20])


@app.route("/health")
def health():
    return jsonify({"status": "healthy", "service": "devops-ai-dashboard"})


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # Pre-populate some history
    for _ in range(20):
        for name in metrics_history:
            val = generate_metric(name)
            metrics_history[name].append({
                "value": val,
                "timestamp": datetime.utcnow().isoformat()
            })

    app.run(host="0.0.0.0", port=8003, debug=True)
