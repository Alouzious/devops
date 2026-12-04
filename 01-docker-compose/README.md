# Task 1: docker-compose.yml for the Kabale University System (Web + MySQL)

## **The Question**

The system being built for Kabale University needs two containers: one running the web application and one running a MySQL database. Write a docker-compose.yml file that defines both services, sets an environment variable for the database root password, maps the web service to host port 80, and ensures the web service starts only after the database service. Describe the purpose of a Docker volume, and describe why the database service in this setup should use one.

## **Folder Structure**

docker-compose.yml is the main file that defines the two services and the volume. The web folder holds the Python web application: Dockerfile builds the image, app.py is the Flask app, and requirements.txt lists the Python packages it needs.

## **Part 1: The docker-compose.yml Explained Line by Line**

The file has three top-level blocks: services, and volumes.

The db service uses the ready-made image mysql:8.0 from Docker Hub. The container_name kabale-db gives the container a fixed, readable name. Under environment, MYSQL_ROOT_PASSWORD sets the database root password, which is the environment variable the question asks for. MYSQL_DATABASE creates an empty database called kabale_db when MySQL starts for the first time. Under volumes, db_data:/var/lib/mysql attaches the named volume db_data to the folder where MySQL keeps its files. The healthcheck runs mysqladmin ping every 5 seconds to test whether MySQL is really ready to accept connections. It tries up to 10 times before it marks the container unhealthy.

The web service is built from the web folder with build: ./web, so Docker reads web/Dockerfile. The ports line "80:5000" maps host port 80 to container port 5000, which is the port the Flask app listens on. This is the port mapping the question asks for. The environment values DB_HOST, DB_PASSWORD and DB_NAME tell the app where the database is and how to log in. DB_HOST is simply db, because Docker Compose lets containers find each other by service name. The depends_on block with condition: service_healthy makes the web service wait until the db service reports healthy. This is how the web service starts only after the database service. Plain depends_on only waits for the container to start, but service_healthy waits until MySQL is truly ready.

The last block, volumes: db_data, declares the named volume so Docker creates and manages it.

## **Part 2: Commands, Their Use and the Meaning of the Output**

**Command 1: Build and start everything**

    docker compose up -d --build

Use: --build builds the web image from the Dockerfile. -d means detached, so the containers run in the background and your terminal stays free. up creates the network, the volume and both containers, in the right order.

Output meaning: You will see build steps such as "FINISHED" for the image build. Then you see lines for Image, Volume, Network and Container. "Built" means the web image was created. "Created" means the volume or network was made. "Healthy" on kabale-db means MySQL passed its health check. "Started" on kabale-web means the web app is running. If you see "address already in use", another program is using host port 80 (in WSL this is usually Apache2). Stop it with: sudo service apache2 stop, then run the command again.

**Command 2: Check the running services**

    docker compose ps

Use: Lists the containers of this project and their state.

Output meaning: The NAME column shows kabale-db and kabale-web. STATUS "Up ... (healthy)" on the database shows MySQL is ready. The PORTS column for the web service should show 0.0.0.0:80->5000/tcp, which proves host port 80 is mapped to container port 5000. If kabale-web is missing from the list, it did not start, so check its logs.

**Command 3: Test the web application**

    curl http://localhost

Use: Sends a request to host port 80, which Docker forwards to the web container.

Output meaning: The correct output is "Kabale University system is running. MySQL version: 8.0.46". This single line proves three things: the web container is running, port 80 is mapped correctly, and the web container connected to the MySQL container using the root password. If you see an "Apache2 Ubuntu Default Page" instead, you are talking to Apache on your computer and not to Docker, so stop Apache.

**Command 4: Confirm the volume exists**

    docker volume ls

Use: Lists all Docker volumes on the machine.

Output meaning: You should see a line like "local 01-docker-compose_db_data". "local" is the driver, meaning the data is stored on this machine. The name starts with the project folder name followed by db_data.

**Command 5: Inspect the volume**

    docker volume inspect 01-docker-compose_db_data

Use: Shows details of the volume.

Output meaning: The Mountpoint field shows the real place on the host where Docker keeps the database files. This is the data that survives when the container is removed.

**Command 6: Read the logs**

    docker compose logs db
    docker compose logs web

Use: Prints what each service has written to its log. Use it whenever something does not work.

Output meaning: In the db logs, the line "ready for connections" means MySQL has finished starting. Warnings about a self signed certificate are normal and safe to ignore. In the web logs, "Running on http://0.0.0.0:5000" means Flask is up. An empty web log usually means the web container never started.

**Command 7: Open a MySQL shell inside the database container**

    docker exec -it kabale-db mysql -uroot -prootpass123 -e "SHOW DATABASES;"

Use: Runs a MySQL command inside the running db container.

Output meaning: The list should include kabale_db, which proves MYSQL_DATABASE worked and the root password variable was applied.

**Command 8: Prove the volume keeps data**

    docker exec -it kabale-db mysql -uroot -prootpass123 -e "USE kabale_db; CREATE TABLE students (id INT, name VARCHAR(50)); INSERT INTO students VALUES (1, 'Test Student');"
    docker compose down
    docker compose up -d
    sleep 20
    docker exec -it kabale-db mysql -uroot -prootpass123 -e "SELECT * FROM kabale_db.students;"

Use: Creates a table, destroys the containers, starts them again and reads the table.

Output meaning: The row "1 Test Student" still appears even though the container was removed. This is the proof that the volume keeps the data.

**Command 9: Stop and remove, keeping the data**

    docker compose down

Use: Stops and removes the containers and the network. The volume stays.

Output meaning: Lines say "Removed" for the containers and the network. The volume is not listed, which means the data is safe.

**Command 10: Stop and remove everything including the data**

    docker compose down -v

Use: Same as above but also deletes the volume. Use it only when you want a fresh empty database.

Output meaning: You will also see the volume marked "Removed". After this, all database data is gone.

## **Part 3: Answer to the Question**

**What is the purpose of a Docker volume?**

A Docker volume is a storage area created and managed by Docker that lives outside the container's own filesystem. A container's filesystem is temporary. When the container is deleted, everything written inside it is deleted too. A volume solves this by keeping data on the host machine and attaching it to a folder inside the container. Its purposes are to keep data after a container stops, is removed or is rebuilt, to share data between containers, to make backups and migration easy because the data is in one known place, and to give better performance for heavy file writing than the container layer. Volumes are managed by Docker, so they do not depend on the folder structure of the host.

**Why should the database service in this setup use one?**

A database exists to store data, and in the Kabale University system that data is student records, courses and results. Without a volume, MySQL writes its files inside the container. If the container is removed, recreated, updated to a new MySQL version or the computer restarts with a rebuild, all that data is lost permanently. With the volume db_data mounted at /var/lib/mysql, which is where MySQL stores its data files, the records survive all of those events. The container becomes disposable while the data stays safe. The volume also makes backups simple, because you only back up one volume. It is also faster and safer for database files than the container layer. For these reasons, any service that keeps important data, and especially a database, should always use a volume.

## **Common Problems and Fixes**

If you get "failed to bind host port 0.0.0.0:80: address already in use", another service uses port 80. In WSL it is usually Apache2. Run sudo service apache2 stop and then docker compose up -d again.

If curl gives "connection refused" right after starting, wait 20 seconds for MySQL and the web app to finish starting and try again.

If you get "Cannot connect to the Docker daemon", start Docker Desktop and turn on WSL integration for your Ubuntu distribution.

If the web page shows a MySQL connection error, check docker compose logs db and confirm the password in the compose file is the same in both services.

## **Clean Up**

    docker compose down
