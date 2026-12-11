# AWS Infrastructure Monitoring & CI/CD Automation

A hands-on Cloud DevOps portfolio project. The goal is to build a CI/CD workflow on AWS and monitor the application host and application behavior.

## Architecture (target)

GitHub → Jenkins → Docker build/test → Amazon ECR → EC2 deployment

Monitoring: Node Exporter → Prometheus → Grafana  
Alerting: Prometheus alert rules → Alertmanager  
Application observability: OpenTelemetry instrumentation/export

## Application

This repository starts with a small Flask service so the project can focus on DevOps implementation.

Endpoints:
- `GET /` — app status, hostname, environment and timestamp
- `GET /health` — health check for Docker/runtime checks
- `GET /version` — application version

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open `http://localhost:5000/health`.

## Build and run with Docker

```bash
docker build -t devops-demo:1.0 .
docker run -d --name devops-demo -p 5000:5000 devops-demo:1.0
docker ps
docker logs devops-demo
curl http://localhost:5000/health
```

Stop and remove:

```bash
docker rm -f devops-demo
```

## Project execution log

Update this section as each phase is completed. Record actual commands, configuration choices, screenshots, errors and fixes. Never add secrets, private keys, account IDs, passwords or access tokens to Git.

| Phase | Scope | Status | Evidence / notes |
|---|---|---|---|
| 1 | AWS EC2, SSH, security groups | In progress | Add instance type, OS, region and connection notes |
| 2 | Flask app, Dockerfile, container deployment | Not started | Add image tag and health-check result |
| 3 | Prometheus and Node Exporter | Not started | Add targets status and scrape configuration |
| 4 | Grafana datasource and CPU/RAM/disk/network dashboards | Not started | Add dashboard screenshots and queries |
| 5 | Jenkins installation and basic pipeline | Not started | Add pipeline stages and build result |
| 6 | ECR, IAM permissions and automated EC2 deployment | Not started | Document least-privilege permissions and rollback |
| 7 | Prometheus alert rules and Alertmanager | Not started | Add alert conditions, routing and test result |
| 8 | OpenTelemetry instrumentation and traces | Not started | Add instrumentation, collector/export path and trace evidence |

## Decisions and environment

Fill these in as the lab is built:
- AWS region: `ap-south-1` (Mumbai)
- Application: Python Flask
- Container registry: Amazon ECR
- CI/CD: Jenkins Pipeline as Code (`Jenkinsfile`)
- Monitoring: Prometheus, Node Exporter and Grafana
- Alerting: Alertmanager
- Application observability: OpenTelemetry

## Security and cost checklist

- Use an EC2 instance role / IAM role where possible; avoid long-lived AWS keys in Jenkins.
- Restrict SSH (port 22) to your current public IP.
- Do not expose Jenkins, Grafana, Prometheus or Node Exporter publicly without appropriate access controls.
- Do not commit `.env`, credentials, PEM files or tokens.
- Stop or terminate lab resources when finished; delete unused ECR images and other billable resources.
- Check AWS Billing regularly.

## Interview preparation

For every phase, add:
1. What problem the component solves.
2. How it is configured in this project.
3. How to verify it works.
4. One failure you encountered and how you diagnosed it.
5. One security or production-readiness consideration.

## Troubleshooting log

| Date | Component | Symptom / error | Root cause | Fix | Verification |
|---|---|---|---|---|---|
| | | | | | |
