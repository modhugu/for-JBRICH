# Use official Python runtime as base image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy the hello script into container
COPY hello.py .

# Make sure Python is unbuffered
ENV PYTHONUNBUFFERED=1

# Run the hello script when container starts
CMD ["python", "hello.py"]
