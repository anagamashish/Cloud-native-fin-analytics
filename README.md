# Cloud‑Native Financial Analytics (Portfolio Project)

A minimal, production‑style **SRE/DevOps** portfolio project that demonstrates:
- **Containerization (Docker)** and **Kubernetes** (Deployments, Services, HPA, Ingress)
- **Observability** with Prometheus metrics and a Grafana dashboard
- **CI/CD** via GitHub Actions (build, scan, test, deploy)
- **SRE mindset** with SLIs/SLOs and incident response playbook
- **Infrastructure as Code** (Terraform skeleton for EKS)

> This runs locally with Docker or on any Kubernetes cluster (minikube, kind, EKS, AKS, GKE).

## Architecture
- `services/api`: Python FastAPI service exposing `/predict` (dummy analytics), `/healthz`, and `/metrics`.
- `k8s`: Kubernetes manifests (Deployment, Service, HPA, Ingress).
- `k8s/monitoring`: Prometheus scrape config and Grafana dashboard (JSON).
- `.github/workflows/ci-cd.yml`: CI/CD pipeline (build, unit test, Docker build/push, kubectl apply).
- `infra/terraform`: EKS cluster skeleton (fill in variables, provider auth, and remote state).

## Quick Start (Docker)
```bash
docker build -t fin-analytics-api:local ./services/api
docker run -p 8000:8000 fin-analytics-api:local
curl -s http://localhost:8000/healthz
curl -s http://localhost:8000/predict -H 'Content-Type: application/json' -d '{"symbol":"AAPL","window":5}'
curl -s http://localhost:8000/metrics
```

## Quick Start (Kubernetes with kind or minikube)
```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/deployment-api.yaml
kubectl apply -f k8s/service-api.yaml
kubectl apply -f k8s/hpa-api.yaml
kubectl apply -f k8s/monitoring/prometheus.yaml
kubectl -n fin-analytics port-forward svc/fin-analytics-api 8000:80
# http://localhost:8000/docs and /metrics
```

## SLIs / SLOs
- **Availability SLI**: HTTP 2xx/3xx responses ÷ total requests. **SLO**: 99.9% monthly.
- **Latency SLI**: p95 response time for `/predict`. **SLO**: p95 < 200ms.
- **Error budget**: 0.1% per month → used to gate releases in CI/CD.

## Incident Playbook
1. Check `/metrics` and Grafana dashboard (error rate & latency panels).
2. `kubectl logs` + `kubectl describe` to debug pods.
3. Roll back: `kubectl rollout undo deployment/fin-analytics-api`.
4. Post-incident RCA with metric snapshots + fix follow-ups.

## Terraform (EKS skeleton)
See `infra/terraform` — fill variables and uncomment the module example.
