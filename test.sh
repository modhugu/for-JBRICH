#!/bin/bash

# Build and Test Script
# This script automates building and testing all DevOps components

set -e

echo "=================================================="
echo "DevOps Project - Build and Test Script"
echo "=================================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print section headers
print_section() {
    echo -e "${BLUE}------- $1 -------${NC}"
    echo ""
}

# Function to print success message
print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

# Function to print warning message
print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

# 1. Test Python Script
print_section "1. Testing Python Script"
if python hello.py | grep -q "Hello, DevOps!"; then
    print_success "hello.py executed successfully"
else
    echo "Error: hello.py did not produce expected output"
    exit 1
fi
echo ""

# 2. Test Shell Script
print_section "2. Testing Shell Script"
if [ -f "scripts/sysinfo.sh" ]; then
    chmod +x scripts/sysinfo.sh
    if bash scripts/sysinfo.sh > /dev/null 2>&1; then
        print_success "sysinfo.sh executed successfully"
        echo ""
        echo "Output:"
        bash scripts/sysinfo.sh
    else
        echo "Error: sysinfo.sh failed"
        exit 1
    fi
else
    echo "Error: scripts/sysinfo.sh not found"
    exit 1
fi
echo ""

# 3. Test Docker (if available)
print_section "3. Testing Docker Build"
if command -v docker &> /dev/null; then
    echo "Building Docker image..."
    docker build -t devops-hello:latest .
    print_success "Docker image built successfully"
    echo ""
    
    echo "Testing Docker container..."
    if docker run --rm devops-hello:latest | grep -q "Hello, DevOps!"; then
        print_success "Docker container runs successfully"
    else
        echo "Error: Docker container did not produce expected output"
        exit 1
    fi
else
    print_warning "Docker not found - skipping Docker tests"
fi
echo ""

# 4. Test Nomad Job File
print_section "4. Validating Nomad Job File"
if [ -f "nomad/hello.nomad" ]; then
    print_success "Nomad job file found"
    echo ""
    echo "Job file content:"
    cat nomad/hello.nomad
else
    echo "Error: nomad/hello.nomad not found"
    exit 1
fi
echo ""

# 5. Validate CI/CD Workflow
print_section "5. Validating CI/CD Workflow"
if [ -f ".github/workflows/ci.yml" ]; then
    print_success "GitHub Actions workflow file found"
    echo ""
    echo "Workflow summary:"
    grep "name:" .github/workflows/ci.yml || true
    grep "on:" .github/workflows/ci.yml || true
else
    echo "Error: .github/workflows/ci.yml not found"
    exit 1
fi
echo ""

# 6. Validate Monitoring Setup
print_section "6. Validating Monitoring Setup"
if [ -f "monitoring/loki_setup.txt" ]; then
    print_success "Loki setup documentation found"
    wc -l monitoring/loki_setup.txt
else
    echo "Error: monitoring/loki_setup.txt not found"
    exit 1
fi
echo ""

# 7. Validate MLFlow Script
print_section "7. Validating MLFlow Script"
if [ -f "mlflow/experiment.py" ]; then
    print_success "MLFlow experiment script found"
    python -m py_compile mlflow/experiment.py
    print_success "MLFlow script syntax is valid"
else
    echo "Error: mlflow/experiment.py not found"
    exit 1
fi
echo ""

# 8. Directory Structure Check
print_section "8. Project Directory Structure"
echo "Checking project structure..."
echo ""
echo "Project files and folders:"
find . -type f -not -path './.git/*' -not -path './.github/workflows/*' | head -20
echo ""

# Summary
print_section "Build and Test Summary"
print_success "All basic validations passed!"
echo ""
echo "Next steps:"
echo "1. Initialize Git: git init"
echo "2. Add remote: git remote add origin https://github.com/yourusername/devops-intern-final.git"
echo "3. Commit: git add . && git commit -m 'Initial DevOps project'"
echo "4. Push: git push -u origin main"
echo ""
echo "Then:"
echo "- Test Docker: docker build -t devops-hello:latest . && docker run --rm devops-hello:latest"
echo "- Start Nomad: nomad job run nomad/hello.nomad"
echo "- Start Loki: docker-compose up -d"
echo "- Run MLFlow: python mlflow/experiment.py"
echo ""
