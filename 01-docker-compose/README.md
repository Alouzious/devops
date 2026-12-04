# Task 1: docker-compose.yml (web + MySQL)

## Files
- docker-compose.yml : defines the db and web services
- web/Dockerfile, web/app.py, web/requirements.txt : the Python web app

## What the compose file does
- db: MySQL 8.0 with root password set by MYSQL_ROOT_PASSWORD
- web: built from ./web, host port 80 mapped to container port 5000
- depends_on with service_healthy: web starts only after db is ready
- db_data: named volume that keeps MySQL data

## Commands
docker compose up -d --build
docker compose ps
curl http://localhost
docker compose logs db
docker compose down        # keeps data
docker compose down -v     # also deletes the volume

## Purpose of a Docker volume
A Docker volume is storage managed by Docker that lives outside the
container's writable layer. Data in a volume stays when the container is
stopped, removed or rebuilt. Volumes can also be shared between containers
and backed up.

## Why the database service should use one
A container's filesystem is temporary. Without a volume, all MySQL data
(students, records, results) is lost when the container is removed or
recreated. With the volume db_data mounted at /var/lib/mysql, the data
survives updates, restarts and rebuilds. Volumes are also faster and safer
for database files than writing into the container layer.
