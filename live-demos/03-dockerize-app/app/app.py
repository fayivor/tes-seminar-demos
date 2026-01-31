"""
A simple web app — before Docker, this only runs on YOUR computer.
After Docker, it runs ANYWHERE in the world.

Technology Excellence Services — Seminar Live Demo
"""

from flask import Flask, render_template_string
import platform
import socket
from datetime import datetime

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dockerized App — TES Demo</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
        * { margin: 0; padding: 0; box-sizing: border-box; }

        body {
            font-family: 'Inter', sans-serif;
            background: #0f172a;
            color: white;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 2rem;
            text-align: center;
        }

        .container-icon {
            font-size: 4rem;
            margin-bottom: 1rem;
        }

        .badge {
            display: inline-block;
            background: rgba(59, 130, 246, 0.15);
            border: 1px solid rgba(59, 130, 246, 0.3);
            color: #60a5fa;
            padding: 0.4rem 1rem;
            border-radius: 9999px;
            font-size: 0.8rem;
            font-weight: 600;
            margin-bottom: 1.5rem;
        }

        h1 {
            font-size: clamp(2rem, 5vw, 3rem);
            font-weight: 800;
            margin-bottom: 0.75rem;
        }

        .highlight { color: #3b82f6; }

        .subtitle {
            font-size: 1rem;
            color: #94a3b8;
            max-width: 500px;
            line-height: 1.6;
            margin-bottom: 2rem;
        }

        .info-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem;
            max-width: 700px;
            width: 100%;
            margin-bottom: 2rem;
        }

        .info-card {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 0.75rem;
            padding: 1.25rem;
            text-align: left;
        }

        .info-label {
            font-size: 0.7rem;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            color: #64748b;
            margin-bottom: 0.5rem;
        }

        .info-value {
            font-size: 1rem;
            font-weight: 700;
            color: #e2e8f0;
        }

        .docker-proof {
            background: rgba(34, 197, 94, 0.1);
            border: 1px solid rgba(34, 197, 94, 0.3);
            border-radius: 0.75rem;
            padding: 1.25rem 2rem;
            max-width: 500px;
            width: 100%;
        }

        .docker-proof h3 {
            color: #22c55e;
            font-size: 0.85rem;
            margin-bottom: 0.5rem;
        }

        .docker-proof p {
            font-size: 0.8rem;
            color: #94a3b8;
            line-height: 1.5;
        }

        .footer {
            margin-top: 2rem;
            font-size: 0.75rem;
            color: #475569;
        }

        .footer a { color: #3b82f6; text-decoration: none; }
    </style>
</head>
<body>
    <div class="container-icon">&#128230;</div>
    <div class="badge">Running Inside a Docker Container</div>
    <h1>This App is <span class="highlight">Containerized</span></h1>
    <p class="subtitle">
        This exact same application can run on any computer in the world —
        Windows, Mac, Linux, or the cloud. That's the power of Docker.
    </p>

    <div class="info-grid">
        <div class="info-card">
            <div class="info-label">Hostname</div>
            <div class="info-value">{{ hostname }}</div>
        </div>
        <div class="info-card">
            <div class="info-label">Operating System</div>
            <div class="info-value">{{ os_info }}</div>
        </div>
        <div class="info-card">
            <div class="info-label">Python Version</div>
            <div class="info-value">{{ python_version }}</div>
        </div>
        <div class="info-card">
            <div class="info-label">Server Time</div>
            <div class="info-value">{{ server_time }}</div>
        </div>
        <div class="info-card">
            <div class="info-label">IP Address</div>
            <div class="info-value">{{ ip_address }}</div>
        </div>
        <div class="info-card">
            <div class="info-label">Architecture</div>
            <div class="info-value">{{ architecture }}</div>
        </div>
    </div>

    <div class="docker-proof">
        <h3>&#9989; Proof This is Running in Docker</h3>
        <p>
            The hostname above is a random string (like "a3f8b2c1") — that's the
            Docker container ID. If you were running this directly on your computer,
            it would show your computer's name instead.
        </p>
    </div>

    <div class="footer">
        Built for the <a href="https://elevatehub.guru/seminar">TES Cloud, DevOps & GenAI Seminar</a>
    </div>
</body>
</html>
"""


@app.route("/")
def home():
    try:
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)
    except Exception:
        hostname = "unknown"
        ip_address = "unknown"

    return render_template_string(
        PAGE,
        hostname=hostname,
        os_info=f"{platform.system()} {platform.release()}",
        python_version=platform.python_version(),
        server_time=datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"),
        ip_address=ip_address,
        architecture=platform.machine(),
    )


@app.route("/health")
def health():
    return {"status": "healthy", "container": socket.gethostname()}


if __name__ == "__main__":
    print("=" * 50)
    print("  App is running!")
    print("  Open http://localhost:5000 in your browser")
    print("=" * 50)
    app.run(host="0.0.0.0", port=5000, debug=True)
