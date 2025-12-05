export COMPOSE_FILE := "docker-compose.yml"

## Just does not yet manage signals for subprocesses reliably, which can lead to unexpected behavior.
## Exercise caution before expanding its usage in production environments.
## For more information, see https://github.com/casey/just/issues/2473 .


# Default command to list all available commands.
default:
    @just --list

# build: Build python image.
build:
    @echo "Building python image..."
    @podman compose build

# up: Start up containers.
up:
    @echo "Starting up containers..."
    @podman compose up -d --remove-orphans

# down: Stop containers.
down:
    @echo "Stopping containers..."
    @podman compose down

# prune: Remove containers and their volumes.
prune *args:
    @echo "Killing containers and removing volumes..."
    @podman compose down -v {{args}}

# logs: View container logs
logs *args:
    @podman compose logs -f {{args}}

# manage: Executes `manage.py` command.
manage +args:
    @podman compose run --rm django python ./manage.py {{args}}


django_start:
    uv run --env-file=.envs/.local gunicorn config.wsgi --timeout 120 --bind 0.0.0.0:8080

django_migrate_up:
    uv run --env-file=.envs/.local manage.py migrate

django_createsuperuser:
    uv run --env-file=.envs/.local manage.py createsuperuser
