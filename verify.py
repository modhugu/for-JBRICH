#!/usr/bin/env python3
"""
DevOps Project Verification Script
Validates all components of the DevOps pipeline
"""

import os
import sys
from pathlib import Path


class ProjectVerifier:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.issues = []
        self.successes = []

    def check_file_exists(self, path, description):
        """Check if a file exists."""
        full_path = self.project_root / path
        if full_path.exists():
            self.successes.append(f"✓ {description}: {path}")
            return True
        else:
            self.issues.append(f"✗ {description}: {path} NOT FOUND")
            return False

    def check_directory_exists(self, path, description):
        """Check if a directory exists."""
        full_path = self.project_root / path
        if full_path.is_dir():
            self.successes.append(f"✓ {description}: {path}/")
            return True
        else:
            self.issues.append(f"✗ {description}: {path}/ NOT FOUND")
            return False

    def check_file_contains(self, path, text, description):
        """Check if a file contains specific text."""
        full_path = self.project_root / path
        if full_path.exists():
            content = full_path.read_text()
            if text in content:
                self.successes.append(f"✓ {description}")
                return True
            else:
                self.issues.append(f"✗ {description}: '{text}' not found in {path}")
                return False
        else:
            self.issues.append(f"✗ {description}: {path} not found")
            return False

    def verify_project(self):
        """Run all verification checks."""
        print("=" * 70)
        print("DevOps Project Verification")
        print("=" * 70)
        print()

        # 1. Root Level Files
        print("📋 Checking Root Level Files...")
        self.check_file_exists("README.md", "Main README")
        self.check_file_exists("hello.py", "Python hello script")
        self.check_file_exists("Dockerfile", "Docker configuration")
        self.check_file_exists("docker-compose.yml", "Docker Compose stack")
        self.check_file_exists("requirements.txt", "Python dependencies")
        self.check_file_exists(".gitignore", "Git ignore rules")
        self.check_file_exists("QUICKSTART.md", "Quick start guide")
        self.check_file_exists("IMPLEMENTATION.md", "Implementation summary")
        print()

        # 2. GitHub Actions
        print("📋 Checking GitHub Actions...")
        self.check_directory_exists(".github", "GitHub workflows directory")
        self.check_directory_exists(".github/workflows", "Workflows subdirectory")
        self.check_file_exists(".github/workflows/ci.yml", "CI/CD workflow")
        self.check_file_contains(".github/workflows/ci.yml", "python hello.py", "CI/CD runs hello.py")
        print()

        # 3. Scripts
        print("📋 Checking Scripts...")
        self.check_directory_exists("scripts", "Scripts directory")
        self.check_file_exists("scripts/sysinfo.sh", "System info script")
        self.check_file_contains("scripts/sysinfo.sh", "whoami", "Script contains whoami")
        self.check_file_contains("scripts/sysinfo.sh", "date", "Script contains date")
        self.check_file_contains("scripts/sysinfo.sh", "df -h", "Script contains df command")
        print()

        # 4. Nomad Configuration
        print("📋 Checking Nomad Configuration...")
        self.check_directory_exists("nomad", "Nomad directory")
        self.check_file_exists("nomad/hello.nomad", "Nomad job file")
        self.check_file_contains("nomad/hello.nomad", 'type = "service"', "Nomad job is service type")
        self.check_file_contains("nomad/hello.nomad", "docker", "Nomad uses Docker driver")
        print()

        # 5. Monitoring
        print("📋 Checking Monitoring Setup...")
        self.check_directory_exists("monitoring", "Monitoring directory")
        self.check_file_exists("monitoring/loki_setup.txt", "Loki setup guide")
        self.check_file_exists("monitoring/loki-config.yml", "Loki configuration")
        self.check_file_exists("monitoring/promtail-config.yml", "Promtail configuration")
        self.check_file_exists("monitoring/grafana-datasources.yml", "Grafana datasources")
        self.check_file_contains("monitoring/loki_setup.txt", "docker-compose", "Loki guide includes docker-compose")
        print()

        # 6. MLFlow
        print("📋 Checking MLFlow Configuration...")
        self.check_directory_exists("mlflow", "MLFlow directory")
        self.check_file_exists("mlflow/experiment.py", "MLFlow experiment script")
        self.check_file_exists("mlflow/README.md", "MLFlow documentation")
        self.check_file_contains("mlflow/experiment.py", "mlflow.log_param", "Script logs parameters")
        self.check_file_contains("mlflow/experiment.py", "mlflow.log_metric", "Script logs metrics")
        print()

        # 7. Docker Files
        print("📋 Checking Docker Configuration...")
        self.check_file_contains("Dockerfile", "python:3.9", "Dockerfile uses Python 3.9")
        self.check_file_contains("Dockerfile", "hello.py", "Dockerfile copies hello.py")
        self.check_file_contains("docker-compose.yml", "grafana/loki", "Docker Compose includes Loki")
        self.check_file_contains("docker-compose.yml", "grafana/grafana", "Docker Compose includes Grafana")
        print()

        # Print results
        print("=" * 70)
        print("Verification Results")
        print("=" * 70)
        print()

        if self.successes:
            print("✅ PASSED CHECKS:")
            print()
            for success in self.successes:
                print(success)
            print()

        if self.issues:
            print("❌ FAILED CHECKS:")
            print()
            for issue in self.issues:
                print(issue)
            print()
            return False
        else:
            print("🎉 All checks passed!")
            return True

    def print_summary(self):
        """Print summary statistics."""
        print()
        print("=" * 70)
        print("Summary")
        print("=" * 70)
        print(f"Total Checks: {len(self.successes) + len(self.issues)}")
        print(f"Passed: {len(self.successes)}")
        print(f"Failed: {len(self.issues)}")
        print()

        if len(self.issues) == 0:
            print("Status: ✅ PROJECT READY FOR SUBMISSION")
        else:
            print("Status: ❌ ISSUES FOUND - See above for details")
        print()


def main():
    """Main entry point."""
    verifier = ProjectVerifier()
    success = verifier.verify_project()
    verifier.print_summary()

    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
