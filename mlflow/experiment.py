#!/usr/bin/env python3
"""
MLFlow Tracking - DevOps Dummy Experiment
This script demonstrates MLFlow tracking capabilities by logging 
a dummy machine learning experiment with parameters and metrics.
"""

import mlflow
import mlflow.sklearn
import random
import time
from datetime import datetime


def log_experiment():
    """Log a dummy ML experiment to MLFlow."""
    
    # Set experiment name
    experiment_name = "DevOps Dummy Experiment"
    mlflow.set_experiment(experiment_name)
    
    # Start a new MLFlow run
    with mlflow.start_run(run_name=f"devops-run-{datetime.now().strftime('%Y%m%d_%H%M%S')}"):
        
        # Log parameters
        learning_rate = 0.01
        batch_size = 32
        epochs = 10
        optimizer = "adam"
        
        print("=" * 60)
        print("MLFlow Experiment: DevOps Dummy Tracking")
        print("=" * 60)
        print()
        
        print("📝 Logging Parameters...")
        mlflow.log_param("learning_rate", learning_rate)
        mlflow.log_param("batch_size", batch_size)
        mlflow.log_param("epochs", epochs)
        mlflow.log_param("optimizer", optimizer)
        
        print(f"  ✓ learning_rate: {learning_rate}")
        print(f"  ✓ batch_size: {batch_size}")
        print(f"  ✓ epochs: {epochs}")
        print(f"  ✓ optimizer: {optimizer}")
        print()
        
        # Simulate training loop and log metrics
        print("📊 Logging Metrics...")
        print()
        
        metrics_log = []
        for epoch in range(1, epochs + 1):
            # Simulate metrics (in real scenario, these would be actual values)
            train_loss = 2.5 - (epoch * 0.15) + random.uniform(-0.05, 0.05)
            train_accuracy = 0.5 + (epoch * 0.04) + random.uniform(-0.02, 0.02)
            val_loss = 2.6 - (epoch * 0.14) + random.uniform(-0.05, 0.05)
            val_accuracy = 0.48 + (epoch * 0.039) + random.uniform(-0.02, 0.02)
            
            # Log metrics with step
            mlflow.log_metric("train_loss", train_loss, step=epoch)
            mlflow.log_metric("train_accuracy", train_accuracy, step=epoch)
            mlflow.log_metric("val_loss", val_loss, step=epoch)
            mlflow.log_metric("val_accuracy", val_accuracy, step=epoch)
            
            metrics_log.append({
                "epoch": epoch,
                "train_loss": train_loss,
                "train_accuracy": train_accuracy,
                "val_loss": val_loss,
                "val_accuracy": val_accuracy
            })
            
            print(f"  Epoch {epoch}/{epochs} - "
                  f"loss: {train_loss:.4f}, "
                  f"acc: {train_accuracy:.4f}, "
                  f"val_loss: {val_loss:.4f}, "
                  f"val_acc: {val_accuracy:.4f}")
            
            time.sleep(0.1)  # Simulate training time
        
        print()
        
        # Log final metrics
        final_accuracy = metrics_log[-1]["train_accuracy"]
        final_loss = metrics_log[-1]["train_loss"]
        
        print("🎯 Final Metrics:")
        print(f"  ✓ Final Training Loss: {final_loss:.4f}")
        print(f"  ✓ Final Training Accuracy: {final_accuracy:.4f}")
        print()
        
        # Log tags
        print("🏷️  Logging Tags...")
        mlflow.set_tag("project", "devops-intern")
        mlflow.set_tag("author", "DevOps Intern")
        mlflow.set_tag("phase", "final-project")
        mlflow.set_tag("date", datetime.now().strftime("%Y-%m-%d"))
        
        print("  ✓ project: devops-intern")
        print("  ✓ author: DevOps Intern")
        print("  ✓ phase: final-project")
        print()
        
        # Log model performance summary
        print("📈 Logging Artifacts...")
        
        # Create and log a summary file
        summary_text = f"""
DevOps Dummy Experiment Summary
==============================

Date: {datetime.now().isoformat()}

Parameters:
-----------
Learning Rate: {learning_rate}
Batch Size: {batch_size}
Epochs: {epochs}
Optimizer: {optimizer}

Final Results:
--------------
Training Loss: {final_loss:.4f}
Training Accuracy: {final_accuracy:.4f}

Experiment Details:
-------------------
This is a dummy experiment to demonstrate MLFlow tracking capabilities
within the DevOps final project pipeline.

All metrics, parameters, and artifacts are tracked for reproducibility
and experiment management.
"""
        
        with open("/tmp/experiment_summary.txt", "w") as f:
            f.write(summary_text)
        
        mlflow.log_artifact("/tmp/experiment_summary.txt")
        print("  ✓ experiment_summary.txt")
        print()
        
        # Get run information
        run_id = mlflow.active_run().info.run_id
        
        print("=" * 60)
        print("✅ Experiment Logged Successfully!")
        print("=" * 60)
        print()
        print(f"Run ID: {run_id}")
        print(f"Experiment Name: {experiment_name}")
        print()
        print("View results with:")
        print("  mlflow ui --host 0.0.0.0 --port 5000")
        print("  Then open: http://localhost:5000")
        print()


if __name__ == "__main__":
    try:
        log_experiment()
    except Exception as e:
        print(f"❌ Error: {e}")
        print()
        print("Make sure MLFlow is installed:")
        print("  pip install mlflow")
        exit(1)
