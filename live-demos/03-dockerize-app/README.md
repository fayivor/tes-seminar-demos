# Demo 03 — Dockerize Any App in 5 Minutes

> **What the audience sees:** You take a regular app, wrap it in a container, and now it can run on any computer in the world — Windows, Mac, Linux, or the cloud.

---

## Watch Me Do It (Live Demo Script)

```bash
# Step 1: Show the app running normally
python app/app.py
# Open http://localhost:5000 → notice the hostname is your computer's name

# Step 2: Now containerize it (2 commands!)
docker build -t my-app .
docker run -p 5000:5000 my-app

# Open http://localhost:5000 → now the hostname is a random container ID
# Same app, but now it runs inside a container! 🎉
```

**Or even simpler (1 command):**
```bash
docker-compose up
```

---

## What Just Happened? (Plain English)

### The Problem Docker Solves

Imagine you baked a perfect cake in your kitchen. Now you want your friend across the country to have the **exact same cake**. You can't just send the recipe — their oven is different, their ingredients are different brands, their kitchen is a different temperature.

Docker solves this by **shipping the entire kitchen**.

Instead of sending just the recipe (your code), Docker packages:
- The code
- All the ingredients (dependencies/libraries)
- The exact oven (operating system)
- The exact temperature settings (configuration)

Into one box called a **container**. Anyone who opens that box gets the exact same result.

### Before Docker vs. After Docker

| Before Docker | After Docker |
|---------------|-------------|
| "It works on my machine" 🤷 | "It works on EVERY machine" ✅ |
| Install Python, pip, libraries manually | Everything included in the container |
| Different behavior on Windows vs Mac vs Linux | Identical behavior everywhere |
| Setting up a new computer takes hours | `docker run` takes 5 seconds |
| "Which version of Python do you have?" | Doesn't matter — container has its own |

### What is a Container?

Think of a container like a **shipping container** on a cargo ship:

```
📦 Your Container
├── Your app code (app.py)
├── Python 3.11
├── Flask library
├── Linux operating system (tiny version)
└── Everything your app needs to run
```

It doesn't matter what ship (computer) carries it — the contents are always the same.

---

## The Dockerfile Explained (Line by Line)

The `Dockerfile` is just a recipe. Here's every line in plain English:

```dockerfile
FROM python:3.11-slim          # Start with Python 3.11 pre-installed
WORKDIR /app                   # Create a folder called /app
COPY app/requirements.txt .    # Copy the list of libraries needed
RUN pip install -r requirements.txt  # Install those libraries
COPY app/ .                    # Copy your actual code
EXPOSE 5000                    # This app uses port 5000
CMD ["python", "app.py"]       # Start the app
```

**That's it. 7 lines.** Any application can be containerized with a similar recipe.

---

## Try It Yourself (Step-by-Step)

### What You Need

1. **Docker Desktop** — Free download:
   - [Windows](https://docs.docker.com/desktop/install/windows-install/)
   - [Mac](https://docs.docker.com/desktop/install/mac-install/)
   - [Linux](https://docs.docker.com/engine/install/)

2. After installing, open Docker Desktop and make sure it's running (look for the whale icon in your taskbar/menu bar)

### Option A: The Simple Way (Docker Compose)

```bash
# 1. Download this project
git clone https://github.com/fayivor/tes-seminar-demos.git
cd tes-seminar-demos/live-demos/03-dockerize-app

# 2. Run it (this one command builds AND starts the container)
docker-compose up

# 3. Open http://localhost:5000 in your browser 🎉

# 4. Press Ctrl+C to stop
```

### Option B: The Step-by-Step Way (Learn What's Happening)

```bash
cd tes-seminar-demos/live-demos/03-dockerize-app

# Step 1: BUILD the container image (like baking the cake)
docker build -t my-app .
# You'll see Docker downloading Python, installing libraries, etc.

# Step 2: RUN the container (like serving the cake)
docker run -p 5000:5000 my-app
# -p 5000:5000 means "connect port 5000 on my computer to port 5000 in the container"

# Step 3: Open http://localhost:5000

# Step 4: Stop the container
# Press Ctrl+C, or in another terminal:
docker stop $(docker ps -q)
```

### Compare: With Docker vs Without Docker

```bash
# WITHOUT Docker — run the app directly:
pip install flask
python app/app.py
# Look at the hostname on the page — it's your computer's name

# WITH Docker — run the app in a container:
docker-compose up
# Look at the hostname — it's a random string (the container ID)
# That proves the app is running inside Docker, not on your computer directly
```

---

## Common Docker Commands (Cheat Sheet)

| Command | What It Does |
|---------|-------------|
| `docker build -t name .` | Build a container image from a Dockerfile |
| `docker run -p 5000:5000 name` | Start a container from an image |
| `docker ps` | List running containers |
| `docker stop <id>` | Stop a container |
| `docker images` | List all images on your computer |
| `docker-compose up` | Build + run with one command |
| `docker-compose down` | Stop and remove containers |

---

## Career Connection

Docker is **the most important DevOps tool**. Every company hiring Cloud or DevOps engineers expects Docker knowledge.

| Role | Average Salary | How They Use Docker |
|------|---------------|-------------------|
| **DevOps Engineer** | $120,000 - $170,000/year | Containerize apps, build CI/CD pipelines |
| **Cloud Engineer** | $110,000 - $160,000/year | Deploy containers to AWS/Azure/GCP |
| **Platform Engineer** | $130,000 - $180,000/year | Build container platforms for dev teams |
| **Backend Developer** | $100,000 - $150,000/year | Package and ship applications |

### Skills You Just Saw

- **Docker** — The industry standard for containerization
- **Dockerfile** — Writing container recipes
- **Docker Compose** — Running multi-container applications
- **Container concepts** — Images, containers, ports, volumes

### Where Docker Leads

```
Docker (you are here)
  ↓
Kubernetes (managing thousands of containers)
  ↓
Cloud platforms (AWS ECS, Azure AKS, Google GKE)
  ↓
$150K+ DevOps / Platform Engineer roles
```

---

## Files in This Project

```
03-dockerize-app/
├── app/
│   ├── app.py              # Simple Flask web app
│   └── requirements.txt    # Python library list (just Flask)
├── Dockerfile              # The container recipe (7 lines)
├── docker-compose.yml      # One-command way to run it
└── README.md               # This file
```

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
