# Demo 07 — Monitor a Live App Like Netflix Does

> **What the audience sees:** A real-time dashboard with live charts, CPU/memory gauges, request counters, and service health — updating every 2 seconds. This is how Netflix, Amazon, and Google watch their systems.

---

## Watch Me Do It (Live Demo Script)

```bash
# Option A: With Docker
docker-compose up

# Option B: Without Docker
pip install flask
python app/main.py

# Open http://localhost:8080
# Watch the metrics update in real time! 📊
```

**During the demo, point out:**
- "See the CPU chart moving? That's real-time data."
- "Notice the error rate spiked? In a real system, that would trigger an alert."
- "See the service health section? If the database goes red, the on-call engineer gets a phone call at 3 AM."
- "Companies pay $135K-$190K for the people who build and manage these dashboards."

---

## What Just Happened? (Plain English)

### What is Monitoring?

When Netflix streams a movie to 200 million people, how do they know everything is working? They can't manually check every server. Instead, they have **monitoring dashboards** — screens covered in charts and numbers that show the health of their entire system in real time.

If something goes wrong (server overloaded, database slow, errors spiking), the dashboard turns red and alerts the on-call engineer.

### What You're Looking At

| Metric | What It Means | Why It Matters |
|--------|--------------|----------------|
| **CPU Usage** | How hard the computer is working | If it hits 100%, the app slows down |
| **Memory** | How much RAM is being used | If it fills up, the app crashes |
| **Requests/sec** | How many users are visiting right now | Sudden spikes can overwhelm servers |
| **Error Rate** | Percentage of failed requests | Even 1% errors = thousands of angry users |
| **Response Time** | How fast pages load | Users leave if it takes > 3 seconds |
| **Service Health** | Is each component working? | If the database dies, everything dies |

### Companies That Use This

Every major tech company has dashboards like this:
- **Netflix** — Monitors streaming quality across 190+ countries
- **Amazon** — Watches thousands of microservices during Prime Day
- **Google** — Tracks billions of search queries per day
- **Uber** — Monitors ride matching in real time

The tools they use (Grafana, Datadog, Prometheus) work on the same principles as this demo.

---

## Try It Yourself (Step-by-Step)

### What You Need

- **Python 3** and **pip**, OR **Docker**

### Quick Start

```bash
git clone https://github.com/fayivor/tes-seminar-demos.git
cd tes-seminar-demos/live-demos/07-live-monitoring

# Run it
pip install flask
python app/main.py

# Open http://localhost:8080
# Leave it running and watch the charts for a few minutes
```

### What to Notice

1. **The charts build up over time** — Each data point is a 2-second snapshot
2. **Occasional spikes** — The simulation injects random anomalies (just like real systems)
3. **Service health changes** — Sometimes a service goes "degraded" (red)
4. **The uptime counter** — Shows how long the system has been running

---

## Career Connection

Monitoring is a core **Site Reliability Engineering (SRE)** and **DevOps** skill.

| Role | Average Salary | How They Use Monitoring |
|------|---------------|----------------------|
| **SRE** | $135,000 - $190,000/year | Build monitoring systems, respond to alerts |
| **DevOps Engineer** | $120,000 - $170,000/year | Set up dashboards and alerting pipelines |
| **Platform Engineer** | $130,000 - $180,000/year | Monitor internal developer platforms |
| **Cloud Engineer** | $110,000 - $160,000/year | Monitor cloud infrastructure and costs |

### Industry Tools

| Tool | Purpose | Used By |
|------|---------|---------|
| **Grafana** | Dashboard visualization | Netflix, Uber, CERN |
| **Prometheus** | Metrics collection | Kubernetes ecosystem |
| **Datadog** | Full observability platform | Airbnb, Samsung, Peloton |
| **PagerDuty** | Incident alerting | Most Fortune 500 companies |

---

## Files in This Project

```
07-live-monitoring/
├── app/
│   ├── main.py              # Flask backend with metric simulation
│   ├── requirements.txt     # Just Flask
│   └── templates/
│       └── dashboard.html   # Real-time dashboard (Chart.js)
├── Dockerfile               # Container recipe
├── docker-compose.yml       # One-command startup
└── README.md                # This file
```

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
