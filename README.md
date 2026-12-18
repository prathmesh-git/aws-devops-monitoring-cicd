# AWS Infrastructure Monitoring & CI/CD Automation

A hands-on Cloud DevOps project that automates application deployment on AWS EC2 using Jenkins and Docker, with infrastructure monitoring, alerting, and application observability.

## Project Overview

This project demonstrates how to build a CI/CD pipeline and monitoring environment for a containerized Flask application hosted on AWS EC2.

The pipeline automatically builds, tests, pushes, and deploys Docker images whenever changes are pushed to the GitHub repository.

Prometheus and Grafana monitor infrastructure metrics, Alertmanager sends email notifications, and OpenTelemetry collects application traces.

## Architecture

```text
                 Developer
                     |
                     v
                GitHub Repo
                     |
                     v
                  Jenkins
                     |
          +----------+----------+
          |          |          |
        Build       Test       Push
          |          |          |
          +----------+----------+
                     |
                     v
                 Docker Hub
                     |
                     v
                 AWS EC2
                     |
              Flask Container
                     |
       +-------------+-------------+
       |             |             |
       v             v             v
  Node Exporter  OpenTelemetry   Application
       |           Collector       |
       v             |              |
   Prometheus       Traces          |
       |             |              |
       v             v              |
    Grafana       Debug Exporter    |
       |
       v
  Alert Rules
       |
       v
  Alertmanager
       |
       v
  Email Notifications
```

## Technology Stack

| Category | Technologies |
|---|---|
| Cloud Platform | AWS EC2 |
| Operating System | Ubuntu |
| Programming Language | Python |
| Application Framework | Flask |
| Containerization | Docker |
| CI/CD | Jenkins |
| Source Control | Git, GitHub |
| Container Registry | Docker Hub |
| Infrastructure Monitoring | Prometheus, Node Exporter |
| Visualization | Grafana |
| Alerting | Alertmanager |
| Application Observability | OpenTelemetry |

## Project Components

### 1. Flask Application

Developed a simple Flask application to demonstrate containerized deployment and application observability.

Application endpoints:

| Endpoint | Description |
|---|---|
| `/` | Displays application information and environment details |
| `/health` | Health-check endpoint |
| `/api/info` | Returns application information in JSON format |

### 2. Docker Containerization

Created a Dockerfile to containerize the Flask application.

Implemented:
- Lightweight Python base image.
- Dependency installation through `requirements.txt`.
- Non-root application user.
- Docker health check.
- Containerized application deployment.

### 3. Jenkins CI/CD Pipeline

Created a Jenkins pipeline using a `Jenkinsfile` to automate the application deployment process.

Pipeline stages:

1. **Checkout:** Retrieves application source code from GitHub.
2. **Build Docker Image:** Builds a Docker image using the application Dockerfile.
3. **Test Container:** Starts a temporary container and verifies the application health endpoint.
4. **Push to Docker Hub:** Pushes versioned and latest Docker images to Docker Hub using Jenkins credentials.
5. **Deploy on EC2:** Pulls the latest build image and deploys the application container on EC2.

The pipeline uses Jenkins build numbers as Docker image tags, allowing version tracking and rollback to earlier images.

### 4. Prometheus and Node Exporter

Configured Prometheus to collect infrastructure metrics from the EC2 instance.

Node Exporter exposes host-level metrics, including:

- CPU utilization
- Memory utilization
- Disk usage
- Network activity
- System information

Prometheus is configured to scrape metrics from:
- Prometheus itself.
- Node Exporter.
- OpenTelemetry Collector.

### 5. Grafana Dashboard

Integrated Grafana with Prometheus as its data source.

Imported the Node Exporter Full dashboard to visualize infrastructure metrics.

The dashboard provides visibility into CPU, memory, disk and network utilization.

### 6. Alertmanager and Email Notifications

Configured Prometheus alert rules and Alertmanager to send email notifications when infrastructure conditions require attention.

Configured alert rules:

| Alert | Condition |
|---|---|
| HighCPUUsage | CPU utilization exceeds 80% for 5 minutes |
| LowAvailableMemory | Available memory falls below 15% for 5 minutes |
| LowDiskSpace | Root filesystem free space falls below 10% for 5 minutes |
| NodeExporterDown | Node Exporter becomes unavailable for 1 minute |

Configured Gmail SMTP integration in Alertmanager.

Tested the notification workflow by stopping Node Exporter and verifying that the alert was triggered and an email notification was received.

### 7. OpenTelemetry Application Observability

Integrated OpenTelemetry into the Flask application using the OpenTelemetry Python SDK and Flask instrumentation.

The application exports traces using OTLP over HTTP to the OpenTelemetry Collector.

Collector configuration:
- OTLP HTTP receiver on port `4318`.
- Debug exporter for trace output.
- Prometheus exporter endpoint on port `8889`.

Verified trace delivery by generating application requests and checking the Collector logs.

The Collector successfully received resource spans and batches of spans from the Flask application.

**Note:** Trace visualization using a separate tracing backend is outside the current project scope.

## Screenshots

All project screenshots are available in `docs/screenshots/`.

### Application and Monitoring

**Flask Application**

![Flask Application](docs/screenshots/webpage.png)

**Prometheus**

![Prometheus](docs/screenshots/prometheus.png)

**Grafana Dashboard**

![Grafana Dashboard](docs/screenshots/grafana-dashboard.png)

### CI/CD Automation

**Jenkins**

![Jenkins Pipeline](docs/screenshots/jenkins.png)

### OpenTelemetry

**OpenTelemetry Collector Receiving Traces**

![OpenTelemetry Traces](docs/screenshots/opentelemetry-traces.png)

## Project Directory Structure

```text
aws-devops-monitoring-cicd/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│
└── docs/
    └── screenshots/
        ├── webpage.png
        ├── prometheus.png
        ├── grafana-dashboard.png
        ├── jenkins.png
        └── opentelemetry-traces.png
```

## Running the Application Locally

Clone the repository:

```bash
git clone https://github.com/prathmesh-git/aws-devops-monitoring-cicd.git

cd aws-devops-monitoring-cicd
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Access the application:

```text
http://localhost:5000
```

## Building and Running with Docker

Build the Docker image:

```bash
docker build -t devops-monitoring-app:local .
```

Run the container:

```bash
docker run -d \
  --name devops-demo \
  -p 5000:5000 \
  devops-monitoring-app:local
```

Verify the container:

```bash
docker ps
```

Test the health endpoint:

```bash
curl http://localhost:5000/health
```

## Troubleshooting and Lessons Learned

During implementation, I encountered and resolved several issues:

| Issue | Resolution |
|---|---|
| AWS ECR authorization denied | Used Docker Hub as the container registry because of an AWS Organizations service control policy restriction. |
| Jenkins Docker permission denied | Added the Jenkins user to the Docker group and restarted Jenkins. |
| Docker container networking issue | Connected the application and OpenTelemetry Collector to the same Docker network. |
| Jenkins test container connection failure | Identified missing OpenTelemetry dependencies in `requirements.txt` and rebuilt the image. |
| Application telemetry not appearing | Verified the application instrumentation, installed dependencies and checked Collector logs. |

## Security Considerations

- Store Docker Hub credentials securely using Jenkins Credentials.
- Never commit passwords, access tokens, private keys or AWS credentials.
- Restrict SSH access through EC2 security groups.
- Avoid exposing monitoring and administration ports publicly.
- Use appropriate IAM permissions for AWS resources.
- Monitor AWS resource usage to control infrastructure costs.

## Project Status

The following components have been implemented and verified:

- [x] Flask application development
- [x] Docker containerization
- [x] AWS EC2 deployment
- [x] Prometheus installation and configuration
- [x] Node Exporter integration
- [x] Grafana dashboard configuration
- [x] Jenkins CI/CD pipeline
- [x] Docker Hub integration
- [x] Automated application deployment
- [x] Prometheus alert rules
- [x] Alertmanager email notifications
- [x] OpenTelemetry Flask instrumentation
- [x] OpenTelemetry Collector integration
- [x] Trace delivery verification

---

**Author:** Prathmesh

**GitHub Repository:** https://github.com/prathmesh-git/aws-devops-monitoring-cicd
