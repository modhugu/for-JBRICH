# DevOps Intern Final Project

## Quick Start Guide

This guide will help you get started with the DevOps pipeline project.

### Prerequisites

- Python 3.9+
- Docker and Docker Compose
- Git
- Nomad (for job orchestration)
- Bash shell

### Quick Setup (5 minutes)

#### 1. Clone and Enter Directory
```bash
git clone https://github.com/yourusername/devops-intern-final.git
cd devops-intern-final
```

#### 2. Test Python Script
```bash
python hello.py
```

#### 3. Make Shell Script Executable
```bash
chmod +x scripts/sysinfo.sh
```

#### 4. Build Docker Image
```bash
docker build -t devops-hello:latest .
docker run --rm devops-hello:latest
```

#### 5. Start Monitoring Stack
```bash
docker-compose up -d
# Access Grafana at http://localhost:3000 (admin/admin)
```

### Component-by-Component Guide

#### Python Script (hello.py)
```bash
python hello.py
```
**Output:** `Hello, DevOps!`

#### Shell Script (scripts/sysinfo.sh)
```bash
bash scripts/sysinfo.sh
```
**Output:** System information (user, date, disk usage)

#### Docker
```bash
# Build
docker build -t devops-hello:latest .

# Run
docker run --rm devops-hello:latest

# Interactive
docker run -it --rm devops-hello:latest /bin/bash
```

#### CI/CD Pipeline
Push code to GitHub and check the **Actions** tab for workflow status.

#### Nomad Deployment
```bash
# Validate
nomad job validate nomad/hello.nomad

# Run
nomad job run nomad/hello.nomad

# Check status
nomad job status hello

# Stop
nomad job stop hello
```

#### Loki Monitoring
Already started with `docker-compose up -d`

- **Loki API:** http://localhost:3100
- **Grafana:** http://localhost:3000 (admin/admin)

Query logs: `{job="devops-hello"}`

#### MLFlow Tracking
```bash
# Install (first time only)
pip install mlflow

# Start UI
mlflow ui --host 0.0.0.0 --port 5000

# Run experiment (in another terminal)
python mlflow/experiment.py

# View results
# Open http://localhost:5000
```

### Project Structure Overview

```
devops-intern-final/
├── hello.py                    # Main Python script
├── Dockerfile                  # Docker containerization
├── docker-compose.yml          # Loki + Grafana + Promtail
├── requirements.txt            # Python dependencies
├── test.sh                     # Build and test script
├── README.md                   # Full documentation
├── QUICKSTART.md              # This file
│
├── scripts/
│   └── sysinfo.sh             # System info script
│
├── .github/workflows/
│   └── ci.yml                 # GitHub Actions CI/CD
│
├── nomad/
│   └── hello.nomad            # Nomad job configuration
│
├── monitoring/
│   ├── loki_setup.txt         # Loki documentation
│   ├── loki-config.yml        # Loki configuration
│   ├── promtail-config.yml    # Promtail configuration
│   └── grafana-datasources.yml # Grafana datasource setup
│
└── mlflow/
    ├── experiment.py           # MLFlow tracking script
    └── README.md              # MLFlow documentation
```

### Useful Commands

```bash
# Test everything
bash test.sh

# View Docker logs
docker-compose logs -f loki
docker-compose logs -f grafana

# Check Docker containers
docker ps

# Stop everything
docker-compose down

# Clean up Docker
docker system prune -a --volumes

# Git operations
git add .
git commit -m "commit message"
git push origin main
```

### Troubleshooting

**Docker not running:**
```bash
# Windows (PowerShell)
Start-Service docker

# Linux
sudo systemctl start docker
```

**Port already in use:**
```bash
# Change ports in docker-compose.yml
# Or kill existing process:
lsof -i :3000  # Find process on port 3000
kill -9 <pid>  # Kill the process
```

**Scripts not executable:**
```bash
chmod +x scripts/sysinfo.sh
chmod +x test.sh
```

### Next Steps

1. ✅ Run `python hello.py` - Verify basic setup
2. ✅ Run `bash scripts/sysinfo.sh` - Test shell scripting
3. ✅ Run `docker build -t devops-hello:latest .` - Test Docker
4. ✅ Run `docker-compose up -d` - Start monitoring
5. ✅ Check GitHub Actions - Verify CI/CD
6. ✅ Run `python mlflow/experiment.py` - Test MLFlow
7. 📝 Update README with your GitHub username
8. 🚀 Push to GitHub

### Getting Help

- Check README.md for detailed documentation
- Review individual component documentation:
  - Docker: See section 3 in README.md
  - CI/CD: See section 4 in README.md
  - Nomad: See section 5 in README.md
  - Loki: See monitoring/loki_setup.txt
  - MLFlow: See mlflow/README.md

### Commands Cheat Sheet

| Task | Command |
|------|---------|
| Run Python script | `python hello.py` |
| Test shell script | `bash scripts/sysinfo.sh` |
| Build Docker image | `docker build -t devops-hello:latest .` |
| Run Docker container | `docker run --rm devops-hello:latest` |
| Start monitoring | `docker-compose up -d` |
| View Grafana | `http://localhost:3000` |
| Query Loki logs | `curl "http://localhost:3100/loki/api/v1/query_range" --data-urlencode 'query={job="devops-hello"}'` |
| Run Nomad job | `nomad job run nomad/hello.nomad` |
| Check job status | `nomad job status hello` |
| Start MLFlow | `mlflow ui --host 0.0.0.0 --port 5000` |
| Run experiment | `python mlflow/experiment.py` |

---

**Happy DevOps Learning!** 🚀

For complete details, see README.md
