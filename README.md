# toyboy-pipeline - a toy traffic monitoring system

A toy cloud-native traffic monitoring platform that simulates, processes, stores, and visualizes real-time traffic data using Kubernetes, Helm, Prometheus, and Grafana.


## Installation

Clone the repository:

```bash
git clone https://github.com/debagiranje/toyboy-pipeline.git
cd toyboy-pipeline
```
Create a Kubernetes cluster using kind:
```bash
kind create cluster
```

Create namespaces:
```bash
kubectl create namespace traffic
kubectl create namespace monitoring
```

Install Prometheus and Grafana:
```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
helm install monitoring prometheus-community/kube-prometheus-stack \  -n monitoring
```
Build Docker images:
```bash
docker build -t simulator:latest ./simulator
docker build -t procesor:latest ./procesor
docker build -t api:latest ./api
```
Load images into kind:
```bash
kind load docker-image simulator:latest
kind load docker-image procesor:latest
kind load docker-image api:latest
```

Deploy the application with Helm:
```bash
helm install traffic . -n traffic
```
## Usage
Check running pods:
```bash
kubectl get pods -n traffic
```
Access API endpoints:
```bash
http://localhost:30007/metrics/current
```

Upgrade deployment after code changes:
```bash
helm upgrade --install traffic . -n traffic
```

View Grafana dashboards:
```bash
kubectl port-forward svc/monitoring-grafana 3000:80 -n monitoring
```
Then open:
```bash
http://localhost:3000
```

## Features
Kubernetes deployment with Helm

Real-time traffic event simulation

Kafka-compatible event streaming with Redpanda

PostgreSQL persistence

Prometheus observability metrics

Grafana dashboards for infrastructure and business metrics

API endpoints for traffic history and current metrics

Cloud-native microservice architecture


## Tech Stack
Kubernetes

Helm

Docker

Python 3.11

FastAPI

PostgreSQL

Redpanda (Kafka-compatible streaming)

Prometheus

Grafana

kind
