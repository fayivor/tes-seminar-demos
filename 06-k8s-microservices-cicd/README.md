# 06 - Kubernetes Microservices with CI/CD

> Full microservices architecture with API Gateway pattern, Kubernetes deployment, and automated GitHub Actions CI/CD pipeline.

**Tech Stack:** Python Flask, Docker, Kubernetes, GitHub Actions, GHCR (Container Registry)

---

## 🎯 Learning Objectives

By building this project, you will learn:

1. **Microservices architecture** — Decomposing an application into independent, deployable services
2. **API Gateway pattern** — Routing, aggregation, and health checking across services
3. **Docker multi-service builds** — Containerizing each service with its own Dockerfile
4. **Kubernetes fundamentals** — Deployments, Services, Namespaces, Ingress, health probes, resource limits
5. **CI/CD pipeline design** — Automated lint → test → build → deploy pipeline with GitHub Actions
6. **Container registry** — Pushing and pulling images from GitHub Container Registry
7. **Service discovery** — How Kubernetes DNS enables inter-service communication

## 🏗️ Architecture

```
                        ┌─────────────────┐
                        │   GitHub Repo    │
                        │   (Push/PR)      │
                        └────────┬────────┘
                                 │
                    ┌────────────▼────────────┐
                    │  GitHub Actions CI/CD    │
                    │  1. Lint & Test          │
                    │  2. Build Docker Images  │
                    │  3. Push to GHCR         │
                    │  4. Deploy to K8s        │
                    └────────────┬────────────┘
                                 │
         ┌───────────────────────▼───────────────────────┐
         │              Kubernetes Cluster                 │
         │                                                 │
         │   ┌─────────────────────────────────────────┐  │
         │   │     Namespace: tes-microservices         │  │
         │   │                                          │  │
         │   │   ┌──────────────────┐                   │  │
         │   │   │   Ingress        │ ← External        │  │
         │   │   │   (nginx)        │   Traffic          │  │
         │   │   └────────┬─────────┘                   │  │
         │   │            │                              │  │
         │   │   ┌────────▼─────────┐                   │  │
         │   │   │  API Gateway     │ LoadBalancer       │  │
         │   │   │  (2 replicas)    │ Port 80            │  │
         │   │   └──┬──────────┬────┘                   │  │
         │   │      │          │                         │  │
         │   │  ┌───▼───┐  ┌──▼────┐                   │  │
         │   │  │ User  │  │ Order │  ClusterIP          │  │
         │   │  │ Svc   │  │ Svc   │  (Internal only)   │  │
         │   │  │(2 rep)│  │(2 rep)│                    │  │
         │   │  └───────┘  └───────┘                    │  │
         │   └──────────────────────────────────────────┘  │
         └─────────────────────────────────────────────────┘
```

### Services

| Service | Port | Type | Purpose |
|---------|------|------|---------|
| **API Gateway** | 5000 | LoadBalancer | Routes requests, health aggregation, dashboard |
| **User Service** | 5001 | ClusterIP | CRUD operations for user management |
| **Order Service** | 5002 | ClusterIP | CRUD operations for order management |

## 🚀 Quick Start

### Option 1: Docker Compose (Local Development)

```bash
# Start all 3 services
docker-compose up --build

# Test the API Gateway
curl http://localhost:5000/
curl http://localhost:5000/health
curl http://localhost:5000/api/users
curl http://localhost:5000/api/orders
curl http://localhost:5000/api/dashboard

# Create a user
curl -X POST http://localhost:5000/api/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Test User", "email": "test@example.com", "role": "SRE"}'

# Create an order
curl -X POST http://localhost:5000/api/orders \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "product": "Cloud Bootcamp", "amount": 2999}'
```

### Option 2: Kubernetes (Minikube or Kind)

```bash
# Start a local cluster
minikube start
# OR: kind create cluster

# Build images (Minikube)
eval $(minikube docker-env)
docker build -t tes-seminar/api-gateway:latest ./services/api-gateway
docker build -t tes-seminar/user-service:latest ./services/user-service
docker build -t tes-seminar/order-service:latest ./services/order-service

# Deploy
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/

# Check status
kubectl -n tes-microservices get pods
kubectl -n tes-microservices get services

# Access the API Gateway
kubectl -n tes-microservices port-forward svc/api-gateway 5000:80
# Open http://localhost:5000
```

### Option 3: Full CI/CD Pipeline

1. Fork this repo to your GitHub account
2. The pipeline runs automatically on push to `main`
3. For K8s deployment, add `KUBECONFIG` secret (base64-encoded kubeconfig)
4. Pipeline stages: Lint → Test → Build → Push → Deploy

## 📁 Project Structure

```
06-k8s-microservices-cicd/
├── services/
│   ├── api-gateway/
│   │   ├── main.py           # Flask API gateway with routing & aggregation
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   ├── user-service/
│   │   ├── main.py           # Flask user CRUD service
│   │   ├── requirements.txt
│   │   └── Dockerfile
│   └── order-service/
│       ├── main.py           # Flask order CRUD service
│       ├── requirements.txt
│       └── Dockerfile
├── k8s/
│   ├── namespace.yaml        # Kubernetes namespace
│   ├── api-gateway.yaml      # Deployment + LoadBalancer Service
│   ├── user-service.yaml     # Deployment + ClusterIP Service
│   ├── order-service.yaml    # Deployment + ClusterIP Service
│   └── ingress.yaml          # Nginx Ingress routing
├── .github/
│   └── workflows/
│       └── ci-cd.yaml        # Full CI/CD pipeline (lint, test, build, deploy)
├── docker-compose.yml        # Local development with all 3 services
└── README.md                 # This file
```

## 🔧 Key Skills Demonstrated

| Skill | How It's Used |
|-------|---------------|
| **Microservices** | 3 independent services communicating via HTTP |
| **API Gateway Pattern** | Central routing, health aggregation, dashboard |
| **Docker** | Multi-service containerization with individual Dockerfiles |
| **Docker Compose** | One-command local development environment |
| **Kubernetes Deployments** | Declarative desired state with replica sets |
| **K8s Services** | LoadBalancer (external) and ClusterIP (internal) |
| **K8s Namespaces** | Logical isolation for the microservices |
| **Health Probes** | Liveness and readiness checks on every service |
| **Resource Limits** | CPU and memory constraints for each pod |
| **K8s Ingress** | HTTP routing with nginx ingress controller |
| **GitHub Actions** | 3-stage CI/CD with matrix builds |
| **Container Registry** | GitHub Packages (GHCR) for image storage |
| **Service Discovery** | K8s DNS for inter-service communication |

## 🔄 CI/CD Pipeline Stages

```
┌──────────┐    ┌──────────┐    ┌──────────┐
│  Stage 1  │───▶│  Stage 2  │───▶│  Stage 3  │
│  TEST     │    │  BUILD    │    │  DEPLOY   │
│           │    │           │    │           │
│ • Lint    │    │ • Docker  │    │ • Update  │
│ • flake8  │    │   build   │    │   images  │
│ • Health  │    │ • Push to │    │ • kubectl │
│   check   │    │   GHCR    │    │   apply   │
│ • Matrix: │    │ • Tag w/  │    │ • Rollout │
│   3 svcs  │    │   SHA     │    │   status  │
└──────────┘    └──────────┘    └──────────┘
 Runs on:        Runs on:        Runs on:
 push + PR       push only       main only
```

## 📡 API Reference

### API Gateway (port 5000)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Service info and endpoint list |
| GET | `/health` | Aggregated health check of all services |
| GET | `/api/users` | List all users |
| GET | `/api/users/<id>` | Get user by ID |
| POST | `/api/users` | Create user `{"name", "email", "role"}` |
| GET | `/api/orders` | List all orders |
| POST | `/api/orders` | Create order `{"user_id", "product", "amount"}` |
| GET | `/api/dashboard` | Aggregated dashboard from all services |

## 🧪 Self-Reflection & Extension Ideas

After completing this project, ask yourself:

- [ ] Can I explain why we use ClusterIP for backend services and LoadBalancer for the gateway?
- [ ] What happens if the user-service pod crashes? How does K8s recover?
- [ ] How does Kubernetes DNS resolve `http://user-service:5001` inside the cluster?
- [ ] What's the difference between a liveness probe and a readiness probe?
- [ ] Could I add a new service to this architecture? What files would I need to create?
- [ ] How would I implement rolling updates with zero downtime?

### Stretch Goals

1. **Add a database** — Deploy PostgreSQL or MongoDB as a StatefulSet
2. **Helm charts** — Package the K8s manifests into a Helm chart
3. **Horizontal Pod Autoscaler** — Auto-scale based on CPU/memory metrics
4. **Service mesh** — Add Istio or Linkerd for observability and traffic management
5. **Secrets management** — Use K8s Secrets or Vault for sensitive configuration
6. **Monitoring** — Add Prometheus + Grafana for service metrics
7. **Rate limiting** — Implement rate limiting in the API gateway
8. **Circuit breaker** — Add retry/timeout patterns for resilient inter-service calls

## 📚 Related Concepts

- [Kubernetes Documentation](https://kubernetes.io/docs/home/)
- [Microservices Patterns (Martin Fowler)](https://martinfowler.com/articles/microservices.html)
- [API Gateway Pattern](https://microservices.io/patterns/apigateway.html)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [12-Factor App](https://12factor.net/)

---

**Built for the [TES Cloud, DevOps & GenAI Seminar](https://elevatehub.guru/seminar)**
