# DevOps Project - Deployment & Setup Guide

**Date:** November 11, 2025  
**Project:** DevOps Intern Final Project - Complete Implementation

---

## 🚀 Getting Started in 30 Minutes

This guide will walk you through setting up and testing all components of the DevOps pipeline.

### Prerequisites Installation

#### 1. Install Python 3.9+
```bash
# Verify Python installation
python --version  # Should be 3.9 or higher
```

#### 2. Install Docker
```bash
# Verify Docker installation
docker --version
docker run hello-world  # Test Docker works
```

#### 3. Install Docker Compose
```bash
# Verify Docker Compose installation
docker-compose --version
```

#### 4. Install Git
```bash
# Verify Git installation
git --version
```

#### 5. Install Nomad (Optional, for job deployment)
```bash
# Download from: https://www.nomadproject.io/downloads
nomad version
```

---

## 📖 Step-by-Step Setup

### Step 1: Verify Project Files (2 minutes)

```bash
# Run verification script
python verify.py
```

**Expected Output:**
```
========================================
DevOps Project Verification
========================================

✅ PASSED CHECKS:
✓ Main README: README.md
✓ Python hello script: hello.py
✓ Docker configuration: Dockerfile
... (more checks)

🎉 All checks passed!
```

### Step 2: Run Python Script (1 minute)

```bash
# Execute the hello script
python hello.py
```

**Expected Output:**
```
Hello, DevOps!
```

### Step 3: Test Shell Script (2 minutes)

```bash
# Make script executable
chmod +x scripts/sysinfo.sh

# Run the script
bash scripts/sysinfo.sh
```

**Expected Output:**
```
=== System Information ===
Current User: <your_username>
Current Date: <current_date>
Disk Usage:
Filesystem      Size  Used Avail Use% Mounted on
...
```

### Step 4: Build Docker Image (3 minutes)

```bash
# Build the Docker image
docker build -t devops-hello:latest .

# Verify image was built
docker images | grep devops-hello
```

### Step 5: Run Docker Container (1 minute)

```bash
# Run the container
docker run --rm devops-hello:latest

# Output should be:
# Hello, DevOps!
```

### Step 6: Start Monitoring Stack (2 minutes)

```bash
# Start Loki, Promtail, and Grafana
docker-compose up -d

# Verify services are running
docker-compose ps

# Expected output:
# CONTAINER ID   IMAGE                  COMMAND
# <id>           grafana/loki:latest    ...
# <id>           grafana/promtail:...   ...
# <id>           grafana/grafana:...    ...
```

### Step 7: Verify Monitoring Stack (2 minutes)

```bash
# Check Loki health
curl http://localhost:3100/ready

# Expected output:
# {"status":"ready"}

# Access Grafana
# Open browser: http://localhost:3000
# Login: admin / admin
```

### Step 8: Initialize Git Repository (3 minutes)

```bash
# Initialize Git
git init

# Configure Git (replace with your info)
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Add all files
git add .

# Create initial commit
git commit -m "Initial DevOps project - all components implemented

- Hello.py Python script
- System info shell script
- Docker containerization
- GitHub Actions CI/CD
- Nomad orchestration configuration
- Grafana Loki monitoring setup
- MLFlow experiment tracking"

# View commit
git log --oneline
```

### Step 9: Set Up GitHub Remote (5 minutes)

```bash
# Create new public repository on GitHub
# Then add remote (replace with your repo URL)
git remote add origin https://github.com/yourusername/devops-intern-final.git

# Verify remote
git remote -v

# Push to GitHub
git branch -M main
git push -u origin main
```

### Step 10: Test MLFlow (3 minutes)

```bash
# Install MLFlow (if not already installed)
pip install mlflow

# Start MLFlow UI (in one terminal)
mlflow ui --host 0.0.0.0 --port 5000

# Run experiment (in another terminal)
python mlflow/experiment.py

# Access MLFlow UI
# Open browser: http://localhost:5000
```

---

## 🧪 Running All Tests

```bash
# Run comprehensive test script
bash test.sh
```

**Expected Output:**
```
==================================================
DevOps Project - Build and Test Script
==================================================

------- 1. Testing Python Script -------
✓ hello.py executed successfully

------- 2. Testing Shell Script -------
✓ sysinfo.sh executed successfully

Output:
=== System Information ===
...

------- 3. Testing Docker Build -------
Building Docker image...
✓ Docker image built successfully

Testing Docker container...
✓ Docker container runs successfully

------- 4. Validating Nomad Job File -------
✓ Nomad job file found
...
```

---

## 📊 Accessing All Services

| Service | URL | Login | Purpose |
|---------|-----|-------|---------|
| Grafana | http://localhost:3000 | admin/admin | Logs & Metrics Dashboard |
| Loki API | http://localhost:3100 | - | Log Aggregation API |
| MLFlow | http://localhost:5000 | - | Experiment Tracking UI |
| GitHub Actions | https://github.com/yourusername/repo/actions | - | CI/CD Pipeline |

---

## 🔍 Monitoring & Debugging

### Check Docker Containers

```bash
# List running containers
docker-compose ps

# View container logs
docker-compose logs -f loki
docker-compose logs -f grafana
docker-compose logs -f promtail

# Access container shell
docker exec -it devops-loki sh
```

### Query Loki Logs

```bash
# Query logs via API
curl -G -s "http://localhost:3100/loki/api/v1/query_range" \
  --data-urlencode 'query={job="devops-hello"}' | jq .

# Real-time log tail
curl -G -s "http://localhost:3100/loki/api/v1/tail" \
  --data-urlencode 'query={job="devops-hello"}'
```

### Check MLFlow Runs

```bash
# List experiments
mlflow experiments list

# List runs
mlflow runs list --experiment-name "DevOps Dummy Experiment"

# Get run details
mlflow runs describe --run-id <run-id>
```

### Monitor Nomad Jobs

```bash
# Check job status
nomad job status hello

# View job allocations
nomad job allocs hello

# Stream job logs
nomad logs -f <allocation-id>

# Inspect job definition
nomad job inspect hello
```

---

## 🛠️ Troubleshooting

### Issue: Docker daemon is not running

**Solution:**
```bash
# Windows
Start-Service docker

# Linux/Mac
sudo systemctl start docker
```

### Issue: Port 3000 or 3100 already in use

**Solution:**
```bash
# Find process using port
lsof -i :3000  # For port 3000

# Kill the process
kill -9 <PID>

# Or modify docker-compose.yml ports
# Change: "3000:3000" to "3001:3000"
```

### Issue: Docker Compose services fail to start

**Solution:**
```bash
# Check logs
docker-compose logs

# Stop all services
docker-compose down

# Remove volumes and restart
docker-compose down -v
docker-compose up -d
```

### Issue: MLFlow command not found

**Solution:**
```bash
# Install MLFlow
pip install mlflow

# Verify installation
mlflow --version
```

### Issue: Nomad job validation fails

**Solution:**
```bash
# Validate job syntax
nomad job validate nomad/hello.nomad

# Check syntax errors and fix them

# Ensure Docker image exists
docker images | grep devops-hello
```

---

## 📝 Common Commands Reference

### Python & Scripts
```bash
python hello.py                          # Run Python script
bash scripts/sysinfo.sh                  # Run shell script
python verify.py                         # Verify project structure
pip install -r requirements.txt          # Install dependencies
```

### Docker
```bash
docker build -t devops-hello:latest .    # Build image
docker run --rm devops-hello:latest      # Run container
docker images                            # List images
docker ps                                # List running containers
docker logs <container-id>               # View container logs
```

### Docker Compose
```bash
docker-compose up -d                     # Start stack
docker-compose down                      # Stop stack
docker-compose ps                        # List services
docker-compose logs -f <service>         # Stream logs
docker-compose restart <service>         # Restart service
```

### Git
```bash
git init                                 # Initialize repository
git add .                                # Stage all changes
git commit -m "message"                  # Commit changes
git push origin main                     # Push to GitHub
git log --oneline                        # View commit history
```

### Nomad
```bash
nomad job validate nomad/hello.nomad     # Validate job file
nomad job run nomad/hello.nomad          # Deploy job
nomad job status hello                   # Check status
nomad job stop hello                     # Stop job
nomad logs -f <alloc-id>                 # View logs
```

### MLFlow
```bash
mlflow ui --host 0.0.0.0 --port 5000    # Start UI
python mlflow/experiment.py              # Run experiment
mlflow experiments list                  # List experiments
mlflow runs list --experiment-name "..."  # List runs
```

---

## ✅ Verification Checklist

- [ ] Python 3.9+ installed and working
- [ ] Docker installed and running
- [ ] Docker Compose installed
- [ ] Git installed
- [ ] `python hello.py` produces "Hello, DevOps!"
- [ ] `bash scripts/sysinfo.sh` shows system info
- [ ] Docker image builds successfully
- [ ] Docker container runs without errors
- [ ] Docker Compose stack starts (Loki, Promtail, Grafana)
- [ ] Grafana accessible at http://localhost:3000
- [ ] Loki API responding at http://localhost:3100
- [ ] Git repository initialized
- [ ] GitHub remote configured
- [ ] Code pushed to GitHub
- [ ] GitHub Actions workflow visible
- [ ] MLFlow UI starts without errors
- [ ] MLFlow experiment runs successfully
- [ ] Nomad job file validates correctly
- [ ] All files present and verified with verify.py

---

## 🎓 Next Steps

### Immediate (5-10 minutes)
1. ✅ Run all verification scripts
2. ✅ Test each component
3. ✅ Push to GitHub

### Short Term (1-2 days)
- [ ] Deploy to actual Nomad cluster
- [ ] Configure production Loki backend
- [ ] Set up alert rules in Grafana
- [ ] Add more detailed logging

### Medium Term (1-2 weeks)
- [ ] Implement full CI/CD with deployments
- [ ] Add unit and integration tests
- [ ] Set up monitoring alerts
- [ ] Create runbooks for common issues

### Long Term (ongoing)
- [ ] Scale to multiple services
- [ ] Implement security best practices
- [ ] Add disaster recovery procedures
- [ ] Optimize resource utilization

---

## 📚 Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Nomad Documentation](https://www.nomadproject.io/docs)
- [Grafana Loki Documentation](https://grafana.com/docs/loki/latest/)
- [MLFlow Documentation](https://mlflow.org/docs/latest/)

---

## 🆘 Getting Help

1. **Check Troubleshooting Section** - Most common issues are listed above
2. **Review Component Documentation** - Each component has detailed README files
3. **View Logs** - Use docker-compose logs or service-specific log commands
4. **Run Verification** - Use verify.py to identify missing components

---

## 📞 Support Contacts

- **GitHub Issues** - Create issues in your repository
- **Docker Community** - https://www.docker.com/community
- **Nomad Community** - https://www.nomadproject.io/community
- **MLFlow Issues** - https://github.com/mlflow/mlflow/issues

---

**Status: ✅ Complete - Ready for Deployment**

All components have been tested and documented. Follow the steps above to set up your DevOps pipeline.

*Generated: November 11, 2025*
