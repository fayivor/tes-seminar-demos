"""
3-Tier App Server — Flask Application
Technology Excellence Services — Seminar Demo Project 05

Simple Flask app that can be tested locally with Docker
before deploying the full infrastructure with Terraform.
"""

from flask import Flask, jsonify, render_template_string
import socket
import os
import psycopg2
from datetime import datetime

app = Flask(__name__)

# Database configuration (from environment)
DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "db"),
    "port": os.environ.get("DB_PORT", "5432"),
    "dbname": os.environ.get("DB_NAME", "appdb"),
    "user": os.environ.get("DB_USER", "dbadmin"),
    "password": os.environ.get("DB_PASSWORD", "localdev123"),
}

DASHBOARD_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>TES 3-Tier App</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: system-ui, sans-serif; background: #f8fafc; color: #1e293b; }
        .header { background: linear-gradient(135deg, #1e40af, #7c3aed); color: white; padding: 2rem; text-align: center; }
        .header h1 { font-size: 1.5rem; }
        .header p { opacity: 0.8; margin-top: 0.5rem; }
        .container { max-width: 900px; margin: 2rem auto; padding: 0 1rem; }
        .card { background: white; border-radius: 0.75rem; padding: 1.5rem; margin-bottom: 1rem; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }
        .card h2 { font-size: 1rem; color: #6366f1; margin-bottom: 1rem; text-transform: uppercase; letter-spacing: 0.05em; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; }
        .stat { text-align: center; padding: 1rem; background: #f1f5f9; border-radius: 0.5rem; }
        .stat-value { font-size: 1.5rem; font-weight: 700; color: #1e40af; }
        .stat-label { font-size: 0.8rem; color: #64748b; margin-top: 0.25rem; }
        .tier-diagram { display: flex; gap: 1rem; align-items: center; justify-content: center; flex-wrap: wrap; padding: 1rem 0; }
        .tier { padding: 1rem 1.5rem; border-radius: 0.5rem; text-align: center; min-width: 150px; }
        .tier-web { background: #dbeafe; border: 2px solid #3b82f6; }
        .tier-app { background: #dcfce7; border: 2px solid #22c55e; }
        .tier-data { background: #fef3c7; border: 2px solid #eab308; }
        .tier h3 { font-size: 0.85rem; }
        .tier p { font-size: 0.75rem; color: #64748b; }
        .arrow { font-size: 1.5rem; color: #94a3b8; }
        .status { display: inline-block; padding: 0.2rem 0.6rem; border-radius: 9999px; font-size: 0.75rem; font-weight: 600; }
        .status-healthy { background: #dcfce7; color: #16a34a; }
        .status-error { background: #fecaca; color: #dc2626; }
        code { background: #f1f5f9; padding: 0.1rem 0.4rem; border-radius: 0.25rem; font-size: 0.85rem; }
        .footer { text-align: center; padding: 2rem; color: #94a3b8; font-size: 0.8rem; }
    </style>
</head>
<body>
    <div class="header">
        <h1>3-Tier AWS Architecture</h1>
        <p>Technology Excellence Services — Seminar Demo</p>
    </div>

    <div class="container">
        <div class="card">
            <h2>Architecture Overview</h2>
            <div class="tier-diagram">
                <div class="tier tier-web"><h3>Web Tier</h3><p>ALB (Public)</p></div>
                <span class="arrow">→</span>
                <div class="tier tier-app"><h3>App Tier</h3><p>EC2 ASG (Private)</p></div>
                <span class="arrow">→</span>
                <div class="tier tier-data"><h3>Data Tier</h3><p>RDS PostgreSQL</p></div>
            </div>
        </div>

        <div class="card">
            <h2>Instance Information</h2>
            <div class="grid">
                <div class="stat">
                    <div class="stat-value">{{ hostname }}</div>
                    <div class="stat-label">Hostname</div>
                </div>
                <div class="stat">
                    <div class="stat-value">{{ timestamp }}</div>
                    <div class="stat-label">Server Time</div>
                </div>
                <div class="stat">
                    <div class="stat-value"><span class="status {{ db_status_class }}">{{ db_status }}</span></div>
                    <div class="stat-label">Database Connection</div>
                </div>
                <div class="stat">
                    <div class="stat-value">{{ db_host }}</div>
                    <div class="stat-label">DB Host</div>
                </div>
            </div>
        </div>

        <div class="card">
            <h2>API Endpoints</h2>
            <p style="margin-bottom: 0.5rem;">Test the application tier REST API:</p>
            <ul style="list-style: none; padding: 0;">
                <li style="padding: 0.3rem 0;"><code>GET /</code> — This dashboard</li>
                <li style="padding: 0.3rem 0;"><code>GET /health</code> — Health check (used by ALB)</li>
                <li style="padding: 0.3rem 0;"><code>GET /api/info</code> — JSON system info</li>
                <li style="padding: 0.3rem 0;"><code>GET /api/db-check</code> — Database connectivity test</li>
            </ul>
        </div>
    </div>

    <div class="footer">
        Built for the <a href="https://elevatehub.guru/seminar" style="color: #6366f1;">TES Cloud, DevOps & GenAI Seminar</a>
    </div>
</body>
</html>
"""


def check_db():
    """Test database connectivity."""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        cur.execute("SELECT version();")
        version = cur.fetchone()[0]
        cur.close()
        conn.close()
        return True, version
    except Exception as e:
        return False, str(e)


@app.route("/")
def index():
    db_ok, db_info = check_db()
    return render_template_string(
        DASHBOARD_HTML,
        hostname=socket.gethostname(),
        timestamp=datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"),
        db_status="Connected" if db_ok else "Disconnected",
        db_status_class="status-healthy" if db_ok else "status-error",
        db_host=DB_CONFIG["host"],
    )


@app.route("/health")
def health():
    return jsonify({"status": "healthy", "hostname": socket.gethostname()})


@app.route("/api/info")
def info():
    return jsonify({
        "service": "tes-3tier-app",
        "hostname": socket.gethostname(),
        "timestamp": datetime.utcnow().isoformat(),
        "database_host": DB_CONFIG["host"],
        "environment": os.environ.get("ENVIRONMENT", "local"),
    })


@app.route("/api/db-check")
def db_check():
    ok, info = check_db()
    return jsonify({"connected": ok, "details": info})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
