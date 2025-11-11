# DevOps Workflow Pipeline - Final Project

**Name:** SAMPATH MODHUGU  
**Date:** November 11, 2025  
**Project Description:** A comprehensive DevOps pipeline demonstrating essential tools and practices including Git, Docker, CI/CD, Nomad orchestration, and monitoring with Grafana Loki.

---

## Table of Contents

1. [Git & GitHub Setup](#1-git--github-setup)
2. [Linux & Scripting Basics](#2-linux--scripting-basics)
3. [Docker Basics](#3-docker-basics)
4. [CI/CD with GitHub Actions](#4-cicd-with-github-actions)
5. [Job Deployment with Nomad](#5-job-deployment-with-nomad)
6. [Monitoring with Grafana Loki(#6-monitoring-with-grafana-loki)
7. [Extra Credit - MLFlow](#7-extra-credit---mlflow)

---

## 1. Git & GitHub Setup

### Overview
This project is hosted on GitHub and demonstrates version control best practices with proper commit messages and repository organization.

### Files
- `README.md` - Project documentation
- `hello.py` - Sample Python script

### How to Run
```bash
# Clone the repository
git clone https://github.com/yourusername/devops-intern-final.git
cd devops-intern-final

# Run the hello script
python hello.py
```

### Output
```
Hello, DevOps!
```

---

## 2. Linux & Scripting Basics

### Overview
A shell script that displays system information including current user, date, and disk usage.

### File Location
`scripts/sysinfo.sh`

### How to Run
```bash
# Navigate to scripts directory
cd scripts

# Make the script executable (if not already)
chmod +x sysinfo.sh

# Run the script
./sysinfo.sh
```

### Expected Output
```
=== System Information ===
Current User: <username>
Current Date: <date and time>
Disk Usage:
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1       100G  50G  50G   50% /
...
```

---

## 3. Docker Basics

### Overview
A Dockerfile that containerizes the `hello.py` script using a Python 3.9 base image.

### File Location
`Dockerfile`

### How to Build and Run

#### Build the Docker Image
```bash
docker build -t devops-hello:latest .
```

#### Run the Docker Container
```bash
docker run --rm devops-hello:latest
```

#### Run in Interactive Mode
```bash
docker run -it --rm devops-hello:latest
```

### Expected Output
```
Hello, DevOps!
```

### Verify Container Works
```bash
# Check image details
docker images | grep devops-hello

# Run container in background
docker run -d --name devops-test devops-hello:latest

# View logs
docker logs devops-test

# Clean up
docker rm devops-test
```

---

## 4. CI/CD with GitHub Actions

### Overview
An automated CI/CD pipeline that runs the hello script on every push to the repository.

### File Location
`.github/workflows/ci.yml`

### Workflow Details
- **Trigger:** Every push to the repository
- **Jobs:** 
  - Checkout code
  - Set up Python 3.9
  - Install dependencies (if any)
  - Run `python hello.py`

### Status Badge
Add this to your GitHub repository description or README for a visual status indicator:

```markdown
![CI/CD Pipeline](https://github.com/yourusername/devops-intern-final/actions/workflows/ci.yml/badge.svg)
```

### How to View Results
1. Push code to GitHub
2. Navigate to **Actions** tab in your repository
3. Click on the latest workflow run
4. View logs to confirm `hello.py` executed successfully

---

## 5. Job Deployment with Nomad

### Overview
A Nomad job configuration file that orchestrates the deployment of the containerized application using the Docker task driver.

### File Location
`nomad/hello.nomad`

### Nomad Job Details
- **Job Type:** service
- **CPU Allocation:** 100 MHz
- **Memory Allocation:** 128 MB
- **Task Driver:** Docker
- **Docker Image:** devops-hello:latest

### How to Run

#### Prerequisites
- Nomad installed and running
- Docker installed and daemon running
- Docker image built: `docker build -t devops-hello:latest .`

#### Deploy the Job
```bash
# Validate the job syntax
nomad job validate nomad/hello.nomad

# Run the job
nomad job run nomad/hello.nomad

# Check job status
nomad job status hello

# View allocations
nomad job allocs hello

# View logs
nomad logs <allocation-id>

# Stop the job
nomad job stop hello
```

### Job Output
The job will:
1. Pull the `devops-hello:latest` Docker image
2. Run a container that executes `python hello.py`
3. Display "Hello, DevOps!" in the container logs
4. Exit gracefully

---

## 6. Monitoring with Grafana Loki

### Overview
Grafana Loki is a log aggregation system optimized for unstructured logs. This setup demonstrates basic log forwarding from containers to Loki.

### File Location
`monitoring/loki_setup.txt`

### How to Set Up Loki

#### Step 1: Start Loki with Docker
```bash
# Run Loki
docker run -d --name loki -p 3100:3100 -v /tmp/loki:/loki grafana/loki:latest

# Run Promtail (log forwarder)
docker run -d --name promtail \
  -v /var/log:/var/log \
  -v /tmp/promtail.yaml:/etc/promtail/config.yml \
  grafana/promtail:latest \
  -config.file=/etc/promtail/config.yml
```

#### Step 2: View Logs in Loki
```bash
# Query logs via HTTP
curl -G -s "http://localhost:3100/loki/api/v1/query_range" \
  --data-urlencode 'query={job="docker"}' \
  --data-urlencode 'start=<unix_timestamp>' \
  --data-urlencode 'end=<unix_timestamp>'
```

#### Step 3: Start Grafana (Optional)
```bash
# Run Grafana
docker run -d --name grafana \
  -p 3000:3000 \
  -e GF_SECURITY_ADMIN_PASSWORD=admin \
  grafana/grafana:latest

# Access: http://localhost:3000
# Default credentials: admin / admin
```

### Integration with Nomad
When running Nomad jobs with the Docker driver:
1. Configure Docker logging driver to forward logs to Loki
2. Update Nomad job file with logging configuration
3. Monitor job output through Loki/Grafana dashboard

### View Logs
```bash
# Using Loki LogQL query
{job="devops-hello"}

# Filter by severity
{job="devops-hello"} | json | level="INFO"
```

---

## 7. Extra Credit - MLFlow

### Overview
MLFlow Tracking is used to log a dummy machine learning experiment, demonstrating tracking and experimentation capabilities.

### File Location
`mlflow/experiment.py`

### How to Run

#### Step 1: Install MLFlow
```bash
pip install mlflow
```

#### Step 2: Start MLFlow Server
```bash
mlflow ui --host 0.0.0.0 --port 5000
```

#### Step 3: Run the Experiment
```bash
python mlflow/experiment.py
```

#### Step 4: View Results
- Open http://localhost:5000 in your browser
- View logged parameters, metrics, and artifacts
- Compare experiments across runs

### Experiment Details
The experiment logs:
- **Parameters:** learning_rate, batch_size, epochs
- **Metrics:** accuracy, loss, validation_accuracy
- **Artifacts:** model files or plots

### Expected Output
```
Experiment: DevOps Dummy Experiment
Run ID: <uuid>
Parameters logged: learning_rate=0.01, batch_size=32, epochs=10
Metrics logged: accuracy=0.85, loss=0.45
```

---

## Project Structure

```
devops-intern-final/
├── README.md                      # Project documentation
├── hello.py                       # Sample Python script
├── Dockerfile                     # Docker container definition
├── .github/
│   └── workflows/
│       └── ci.yml               # GitHub Actions CI/CD pipeline
├── scripts/
│   └── sysinfo.sh               # System info shell script
├── nomad/
│   └── hello.nomad              # Nomad job configuration
├── monitoring/
│   └── loki_setup.txt           # Loki setup instructions
└── mlflow/
    ├── experiment.py            # MLFlow experiment script
    └── README.md                # MLFlow documentation
```

---

## Getting Started

### Clone and Explore
```bash
git clone https://github.com/yourusername/devops-intern-final.git
cd devops-intern-final
```

### Run Each Component
1. **Python Script:** `python hello.py`
2. **Shell Script:** `cd scripts && ./sysinfo.sh`
3. **Docker:** `docker build -t devops-hello:latest . && docker run --rm devops-hello:latest`
4. **CI/CD:** Push to GitHub and check Actions tab
5. **Nomad:** `nomad job run nomad/hello.nomad`
6. **Loki:** Follow monitoring setup instructions
7. **MLFlow:** Follow experiment instructions

---

## Technologies Used

- **Git & GitHub** - Version control and repository hosting
- **Python 3.9** - Application runtime
- **Bash** - Shell scripting for system automation
- **Docker** - Container orchestration
- **GitHub Actions** - CI/CD automation
- **Nomad** - Workload orchestration
- **Grafana Loki** - Log aggregation
- **MLFlow** - Experiment tracking (optional)

---

## Notes

- Ensure all scripts are executable: `chmod +x scripts/sysinfo.sh`
- Docker must be running for container operations
- Nomad server should be running for job deployment
- Adjust resource allocations based on your environment
- Loki setup assumes local Docker environment

---

## Contact

For questions or contributions, please open an issue or submit a pull request on GitHub.

---

*Last Updated: November 11, 2025*
