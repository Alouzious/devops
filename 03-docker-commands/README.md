# Task 3: Docker Commands (Build, List, Run, Stop and Remove)

## **The Question**

Write the Docker commands needed to build an image named results-app:1.0 from a Dockerfile in the current directory, list all Docker images on the machine, run a container from results-app:1.0 in detached mode mapping host port 5000 to container port 5000, and stop and then remove that running container.

## **Folder Structure**

Dockerfile holds the instructions to build the image. app.py is a small Flask application that returns the text "Results app version 1.0 is running". requirements.txt lists flask, the only package the app needs.

## **Part 1: The Dockerfile Explained Line by Line**

    FROM python:3.12-slim
    WORKDIR /app
    COPY requirements.txt .
    RUN pip install --no-cache-dir -r requirements.txt
    COPY app.py .
    EXPOSE 5000
    CMD ["python", "app.py"]

FROM python:3.12-slim chooses the base image, a small Linux system with Python 3.12 already installed. WORKDIR /app sets the folder inside the image where the next commands run. COPY requirements.txt . copies the package list into the image. RUN pip install installs Flask while the image is being built. COPY app.py . copies the application code. EXPOSE 5000 documents that the app listens on port 5000. CMD starts the app when a container is created from the image. The requirements file is copied before the code so that Docker can reuse the cached install layer when only app.py changes, which makes later builds faster.

## **Part 2: The Four Required Commands, Their Use and the Meaning of the Output**

**Command 1: Build the image named results-app:1.0**

    docker build -t results-app:1.0 .

Use: docker build creates an image from a Dockerfile. The option -t gives the image a name and tag, here the name results-app and the tag 1.0. The dot at the end means "use the Dockerfile in the current directory". You must run it from inside 03-docker-commands.

Output meaning: You see numbered steps such as [1/5], [2/5] and so on, one for each Dockerfile instruction. The word CACHED on a step means Docker reused an earlier result and skipped the work. The lines "exporting to image" and "naming to docker.io/library/results-app:1.0" at the end mean the build succeeded. If you see "failed to read dockerfile", you are in the wrong folder.

**Command 2: List all Docker images**

    docker images

Use: Shows every image stored on the machine.

Output meaning: The table has the columns REPOSITORY, TAG, IMAGE ID, CREATED and SIZE. You must see a row with REPOSITORY results-app and TAG 1.0. This row proves that Command 1 worked. The IMAGE ID is the unique short ID of the image. CREATED shows how long ago it was built. SIZE shows how much disk space it uses. You will also see python 3.12-slim, which is the base image the build downloaded.

**Command 3: Run a container in detached mode with port mapping**

    docker run -d -p 5000:5000 --name results-app results-app:1.0

Use: docker run creates and starts a container from an image. The option -d means detached, so the container runs in the background and your terminal stays free. The option -p 5000:5000 maps host port 5000 to container port 5000, in the format host:container. The option --name gives the container a readable name so you can stop it easily. The last part, results-app:1.0, is the image to run.

Output meaning: Docker prints one long string of letters and numbers. This is the full container ID and it means the container was created and started. If you see "port is already allocated", another program uses port 5000, so stop it or change the host port. If you see "container name is already in use", an old container with that name exists, so remove it with docker rm -f results-app.

**Command 3b: Check that it is running and test it**

    docker ps
    curl http://localhost:5000

Use: docker ps lists the running containers. curl sends a request to port 5000 on your machine.

Output meaning: The docker ps table has the columns CONTAINER ID, IMAGE, COMMAND, CREATED, STATUS, PORTS and NAMES. You should see IMAGE results-app:1.0, STATUS "Up" and PORTS 0.0.0.0:5000->5000/tcp, which confirms the port mapping. The curl output "Results app version 1.0 is running" proves the application inside the container answers through the mapped port.

**Command 3c: Read the container logs**

    docker logs results-app

Use: Prints what the application wrote while running.

Output meaning: You see Flask lines such as "Running on http://0.0.0.0:5000" and a line for each request, for example "GET / HTTP/1.1 200". The code 200 means the request succeeded.

**Command 4: Stop and then remove the container**

    docker stop results-app
    docker rm results-app

Use: docker stop shuts the container down in a clean way. docker rm deletes the stopped container. The order matters, because a running container cannot be removed without the force option.

Output meaning: Each command prints the container name, results-app, which confirms it worked. Check with docker ps -a, which lists all containers, running or stopped. The row for results-app should no longer appear. The image results-app:1.0 is still there in docker images, because removing a container does not remove its image.

**Optional: Remove the image too**

    docker rmi results-app:1.0

Use: Deletes the image from the machine.

Output meaning: You see "Untagged: results-app:1.0" and "Deleted" lines. After this, docker images no longer lists it.

## **Part 3: Answer to the Question**

The four commands that answer the question are these.

    docker build -t results-app:1.0 .
    docker images
    docker run -d -p 5000:5000 results-app:1.0
    docker stop results-app && docker rm results-app

The first command builds the image named results-app:1.0 from the Dockerfile in the current directory. The second lists all images on the machine. The third runs a container from results-app:1.0 in detached mode and maps host port 5000 to container port 5000. The fourth stops the running container and then removes it. In the fourth command the container is addressed by the name given with --name results-app. If you run the container without a name, Docker gives it a random name, and you must use the name or the container ID from docker ps instead.

## **Common Problems and Fixes**

If you get "Cannot connect to the Docker daemon", start Docker Desktop and turn on WSL integration for your Ubuntu distribution.

If you get "port is already allocated", run docker ps to find the container using port 5000 and stop it, or map a different host port such as -p 5001:5000.

If curl gives "connection refused" right after docker run, wait two seconds and try again, because Flask needs a moment to start.

If docker build says "failed to read dockerfile", you are not inside the 03-docker-commands folder.

## **Clean Up**

    docker stop results-app
    docker rm results-app
    docker rmi results-app:1.0
