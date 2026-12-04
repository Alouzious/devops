# Task 3: Docker commands

## 1. Build the image results-app:1.0 from the Dockerfile in this folder
docker build -t results-app:1.0 .

## 2. List all Docker images
docker images

## 3. Run in detached mode, host port 5000 to container port 5000
docker run -d -p 5000:5000 --name results-app results-app:1.0

Check it:
docker ps
curl http://localhost:5000

## 4. Stop and then remove the container
docker stop results-app
docker rm results-app
