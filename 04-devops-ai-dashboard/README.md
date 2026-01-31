# 04 - DevOps AI Dashboard

> Real-time infrastructure monitoring dashboard with AI-powered anomaly detection.

**Tech Stack:** Python, Flask, Chart.js, Docker, Kubernetes

---

## 🎯 Learning Objectives

By building this project, you will learn:

1. **Real-time monitoring** — How to collect, store, and display infrastructure metrics
2. **AI anomaly detection** — Statistical methods (Z-score) to automatically flag abnormal behavior
3. **Dashboard design** — Building professional dark-themed monitoring UIs with live charts
4. **Containerization** — Packaging a Flask app with Docker for consistent deployments
5. **Kubernetes deployment** — Running your dashboard on K8s with health checks and auto-scaling

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│                   Browser                        │
│   ┌──────────┐  ┌──────────┐  ┌──────────────┐ │
│   │  Metric  │  │  Charts  │  │   Anomaly    │ │
│   │  Cards   │  │ (Chart.js)│  │   Alerts     │ │
│   └────┬─────┘  └────┬─────┘  └──────┬───────┘ │
│        │              │               │          │
│        └──────────┬───┘───────────────┘          │
│               fetch every 3s                     │
└───────────────────┬─────────────────────────────┘
                    │
        ┌───────────▼───────────┐
        │     Flask Backend      │
        │                        │
        │  ┌──────────────────┐  │
        │  │ Metric Simulator │  │
        │  │ (sinusoidal +    │  │
        │  │  random noise +  │  │
        │  │  anomaly inject) │  │
        │  └────────┬─────────┘  │
        │           │            │
        │  ┌────────▼─────────┐  │
        │  │  AI Anomaly      │  │
        │  │  Detection       │  │
        │  │  (Z-Score)       │  │
        │  └──────────────────┘  │
        └────────────────────────┘
```

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
docker-compose up --build
# Open http://localhost:8003
```

### Option 2: Run Locally

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate     # macOS/Linux
# venv\Scripts\activate      # Windows

# Install dependencies
pip install -r app/requirements.txt

# Run the app
python app/main.py
# Open http://localhost:8003
```

### Option 3: Kubernetes

```bash
# Build the Docker image
docker build -t devops-ai-dashboard:latest .

# Deploy to your cluster
kubectl apply -f k8s/deployment.yaml

# Access the service
kubectl port-forward svc/devops-ai-dashboard 8003:80
```

## 📊 What You'll See

The dashboard displays six real-time metrics:

| Metric | Description | Refresh Rate |
|--------|------------|--------------|
| CPU Usage | Processor utilization percentage | 3 seconds |
| Memory Usage | RAM utilization percentage | 3 seconds |
| Request Rate | Incoming HTTP requests per second | 3 seconds |
| Error Rate | Percentage of failed requests | 3 seconds |
| Response Time | Average response latency in ms | 3 seconds |
| Disk I/O | Disk throughput in MB/s | 3 seconds |

Plus:
- **Live charts** — CPU/Memory and Request/Error trends over last 60 data points
- **Service health table** — Status of 6 microservices with uptime and instance count
- **AI anomaly alerts** — Banner notifications when Z-score exceeds threshold
- **Anomaly log** — Historical record of all detected anomalies

## 🤖 How the AI Anomaly Detection Works

The system uses **Z-Score statistical analysis** to detect anomalies:

```
Z-Score = (Current Value - Mean) / Standard Deviation
```

1. **Data collection**: Each metric maintains a rolling window of 60 historical values
2. **Statistical baseline**: Mean and standard deviation are calculated from the window
3. **Anomaly scoring**: When a new value arrives, its Z-score is computed
4. **Alert thresholds**:
   - `Z > 2.5` → **Warning** (unusual but not critical)
   - `Z > 3.5` → **Critical** (requires immediate attention)
5. **Direction detection**: Identifies whether the anomaly is a spike or drop

### Why Z-Score?

In real-world DevOps, teams use tools like Prometheus + Grafana with alerting rules. Z-score is a simple but effective anomaly detection method that:
- Adapts to changing baselines (rolling window)
- Doesn't require training data (statistical, not ML)
- Is computationally lightweight for real-time use
- Can be extended with more sophisticated methods (Isolation Forest, LSTM)

## 📁 Project Structure

```
04-devops-ai-dashboard/
├── app/
│   ├── main.py              # Flask backend + metric simulation + anomaly detection
│   ├── requirements.txt     # Python dependencies
│   └── templates/
│       └── dashboard.html   # Dark-themed real-time dashboard UI
├── k8s/
│   └── deployment.yaml      # Kubernetes Deployment + Service
├── Dockerfile               # Container image definition
├── docker-compose.yml       # One-command local setup
└── README.md                # This file
```

## 🔧 Key Skills Demonstrated

| Skill | How It's Used |
|-------|---------------|
| **Python/Flask** | REST API serving metrics and anomaly data |
| **Statistical AI** | Z-score anomaly detection on streaming data |
| **Chart.js** | Real-time line charts with dual Y-axes |
| **Docker** | Containerized deployment with Gunicorn |
| **Kubernetes** | Deployment manifest with health probes and resource limits |
| **Frontend** | Professional dark-themed dashboard with CSS Grid |
| **REST APIs** | Four JSON endpoints for metrics, history, services, anomalies |

## 🧪 Self-Reflection & Extension Ideas

After completing this project, ask yourself:

- [ ] Can I explain what a Z-score is and why it's useful for monitoring?
- [ ] Could I replace the simulated data with real Prometheus metrics?
- [ ] How would I add email/Slack alerting when anomalies are detected?
- [ ] What are the limitations of Z-score vs. ML-based anomaly detection?
- [ ] How would I persist anomaly history to a database?

### Stretch Goals

1. **Add Prometheus integration** — Replace simulated metrics with real scraping
2. **Slack/email alerts** — Send notifications on critical anomalies
3. **Multi-server support** — Monitor multiple hosts from one dashboard
4. **Machine learning** — Replace Z-score with Isolation Forest or LSTM
5. **Grafana comparison** — Run Grafana alongside and compare dashboards

## 📚 Related Concepts

- [Prometheus Monitoring](https://prometheus.io/docs/introduction/overview/)
- [Grafana Dashboards](https://grafana.com/docs/)
- [Z-Score in Anomaly Detection](https://en.wikipedia.org/wiki/Standard_score)
- [SRE Monitoring Best Practices (Google)](https://sre.google/sre-book/monitoring-distributed-systems/)

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
