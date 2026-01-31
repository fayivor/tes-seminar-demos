"""
Live Monitoring Dashboard — Watch Your App in Real Time
Technology Excellence Services — Seminar Live Demo 07

A simple Flask dashboard that shows real-time CPU, memory, requests,
and errors — just like Netflix, Amazon, and Google monitor their systems.

Run: python app/main.py
Open: http://localhost:8080
"""

from flask import Flask, render_template, jsonify
import random
import math
import time
from datetime import datetime

app = Flask(__name__)

start_time = time.time()

# Simulated services
SERVICES = [
    {"name": "Web Server", "emoji": "🌐"},
    {"name": "Database", "emoji": "🗄️"},
    {"name": "Cache (Redis)", "emoji": "⚡"},
    {"name": "Message Queue", "emoji": "📬"},
    {"name": "Storage (S3)", "emoji": "📦"},
]


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/api/metrics")
def metrics():
    """Generate simulated real-time metrics."""
    t = time.time() - start_time

    # Simulate realistic metrics with sine waves + noise
    cpu = max(0, min(100, 40 + 20 * math.sin(t / 15) + random.gauss(0, 5)))
    memory = max(0, min(100, 55 + 10 * math.sin(t / 25) + random.gauss(0, 3)))
    requests_per_sec = max(0, 800 + 300 * math.sin(t / 10) + random.gauss(0, 40))
    errors = max(0, 2 + 1.5 * math.sin(t / 20) + random.gauss(0, 0.8))
    response_time = max(10, 120 + 40 * math.sin(t / 18) + random.gauss(0, 15))

    # Inject occasional spikes (makes the demo more exciting)
    if random.random() < 0.03:
        cpu *= 1.8
        errors *= 3

    # Service health
    services = []
    for svc in SERVICES:
        healthy = random.random() > 0.05  # 95% chance of being healthy
        services.append({
            "name": svc["name"],
            "emoji": svc["emoji"],
            "status": "healthy" if healthy else "degraded",
            "latency": f"{random.randint(1, 50)}ms",
        })

    return jsonify({
        "cpu": round(cpu, 1),
        "memory": round(memory, 1),
        "requests": round(requests_per_sec),
        "errors": round(errors, 1),
        "response_time": round(response_time),
        "services": services,
        "timestamp": datetime.utcnow().isoformat(),
        "uptime": f"{int(t // 3600)}h {int((t % 3600) // 60)}m {int(t % 60)}s",
    })


if __name__ == "__main__":
    print("=" * 55)
    print("  📊 Live Monitoring Dashboard")
    print("  Open http://localhost:8080 in your browser")
    print("  Watch the metrics update in real time!")
    print("=" * 55)
    app.run(host="0.0.0.0", port=8080, debug=True)
