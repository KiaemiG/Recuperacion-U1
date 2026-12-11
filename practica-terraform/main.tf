terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_image" "web" {
  name = "mi-web:1.0"
  build {
    context = "."
  }
}

resource "docker_container" "web" {
  name  = "mi-web"
  image = docker_image.web.image_id
  ports {
    internal = 80
    external = 8080
  }
}
