job "hello" {
  datacenters = ["dc1"]
  type        = "service"

  group "web" {
    count = 1

    task "hello-docker" {
      driver = "docker"

      config {
        image = "devops-hello:latest"
        ports = []
        
        # Ensure container runs and exits cleanly
        force_pull = false
      }

      resources {
        cpu    = 100  # MHz
        memory = 128  # MB
      }

      # Restart policy
      restart {
        attempts = 2
        interval = "30m"
        delay    = "5s"
        mode     = "fail"
      }

      # Service registration
      service {
        name = "hello-service"
        port = "http"
        tags = ["devops", "hello"]
        
        check {
          type     = "exec"
          command  = "/bin/sh"
          args     = ["-c", "sleep 1"]
          interval = "10s"
          timeout  = "5s"
        }
      }

      # Logging configuration
      logs {
        max_files     = 5
        max_file_size = 10
      }
    }
  }
}
