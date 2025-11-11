# MLFlow Tracking - Extra Credit Documentation

## Overview

MLFlow is an open-source platform for managing the complete machine learning lifecycle, including experiment tracking, model packaging, and deployment.

## Setup

### Installation

```bash
pip install mlflow
```

### Start MLFlow Server

```bash
mlflow ui --host 0.0.0.0 --port 5000
```

Then open http://localhost:5000 in your browser.

## Running the Experiment

### Execute the Dummy Experiment

```bash
python mlflow/experiment.py
```

### Expected Output

```
============================================================
MLFlow Experiment: DevOps Dummy Tracking
============================================================

📝 Logging Parameters...
  ✓ learning_rate: 0.01
  ✓ batch_size: 32
  ✓ epochs: 10
  ✓ optimizer: adam

📊 Logging Metrics...

  Epoch 1/10 - loss: 2.3456, acc: 0.5234, val_loss: 2.3567, val_acc: 0.5123
  Epoch 2/10 - loss: 2.1876, acc: 0.5645, val_loss: 2.2012, val_acc: 0.5512
  ...
  Epoch 10/10 - loss: 0.5234, acc: 0.8567, val_loss: 0.5456, val_acc: 0.8423

🎯 Final Metrics:
  ✓ Final Training Loss: 0.5234
  ✓ Final Training Accuracy: 0.8567

🏷️ Logging Tags...
  ✓ project: devops-intern
  ✓ author: DevOps Intern
  ✓ phase: final-project

📈 Logging Artifacts...
  ✓ experiment_summary.txt

============================================================
✅ Experiment Logged Successfully!
============================================================

Run ID: <uuid>
Experiment Name: DevOps Dummy Experiment
```

## Features Demonstrated

### 1. Parameter Logging
- Learning Rate: 0.01
- Batch Size: 32
- Epochs: 10
- Optimizer: adam

### 2. Metric Tracking
- Training Loss (per epoch)
- Training Accuracy (per epoch)
- Validation Loss (per epoch)
- Validation Accuracy (per epoch)

### 3. Tag Management
- Project identification
- Author information
- Phase tracking
- Date recording

### 4. Artifact Storage
- Experiment summary files
- Training logs
- Model checkpoints (in real scenarios)

## Viewing Experiments

### Web UI

1. Open http://localhost:5000
2. Navigate to "Experiments"
3. Click on "DevOps Dummy Experiment"
4. View runs with all logged parameters and metrics

### Command Line

```bash
# List experiments
mlflow experiments list

# Get experiment details
mlflow experiments get-by-name "DevOps Dummy Experiment"

# List runs for an experiment
mlflow runs list --experiment-name "DevOps Dummy Experiment"
```

## Integration with DevOps Pipeline

MLFlow tracking can be integrated into the CI/CD pipeline:

1. **Training Stage:** Log parameters and metrics during training
2. **Validation Stage:** Track validation metrics
3. **Comparison:** Compare multiple runs to identify best models
4. **Deployment:** Use MLFlow to manage model versions and registry

### CI/CD Integration Example

Add to GitHub Actions workflow:

```yaml
- name: Run ML Experiment
  run: |
    pip install mlflow scikit-learn
    python mlflow/experiment.py
    
- name: Log Metrics
  run: |
    mlflow ui --host 0.0.0.0 --port 5000 &
    sleep 5
    curl http://localhost:5000
```

## Production Considerations

### Model Registry

```bash
mlflow models register-model \
  --model-uri runs:/<run-id>/model \
  --name "devops-hello-model"
```

### Model Serving

```bash
mlflow models serve -m models:/devops-hello-model/1
```

### Tracking Backend

For production, use a persistent backend:

```bash
# Backend store
mlflow server \
  --backend-store-uri postgresql://user:password@host/mlflow \
  --default-artifact-root s3://bucket/mlflow
```

## Best Practices

1. **Consistent Naming:** Use clear experiment and run names
2. **Tag Everything:** Tag runs with project, author, and date
3. **Log Parameters:** Log all hyperparameters
4. **Track Metrics:** Log metrics at regular intervals
5. **Store Artifacts:** Archive important files and models
6. **Clean Up:** Remove old runs periodically

## Additional Resources

- [MLFlow Documentation](https://mlflow.org/docs/latest/index.html)
- [MLFlow GitHub](https://github.com/mlflow/mlflow)
- [MLFlow Tutorial](https://mlflow.org/docs/latest/tutorials-and-examples/index.html)

---

*Last Updated: November 11, 2025*
