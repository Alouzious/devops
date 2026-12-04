# Task 1: docker-compose.yml for the Kabale University System (Web + MySQL)

## **The Question**

The system being built for Kabale University needs two containers: one running the web application and one running a MySQL database. Write a docker-compose.yml file that defines both services, sets an environment variable for the database root password, maps the web service to host port 80, and ensures the web service starts only after the database service. Describe the purpose of a Docker volume, and describe why the database service in this setup should use one.

## **Folder Structure**

docker-compose.yml is the main file that defines the two services and the volume. The web folder holds the Python web application: Dockerfile builds the image, app.py is the Flask app, and requirements.txt lists the Python packages it needs.

## **Part 1: The docker-compose.yml Explained**

The db service uses the ready-made image mysql:8.0 from Docker Hub. The container_name kabale-db gives the container a fixed name. Under environment, MYSQL_ROOT_PASSWORD sets the database root password, which is the environment variable the question asks for. MYSQL_DATABASE creates a database called kabale_db when MySQL starts for the first time. Under volumes, db_data:/var/lib/mysql attaches the named volume db_data to the folder where MySQL keeps its files. The healthcheck runs mysqladmin ping every 5 seconds to test whether MySQL is ready to accept connections.

The web service is built from the web folder with build: ./web, so Docker reads web/Dockerfile. The ports line "80:5000" maps host port 80 to container port 5000, which is the port the Flask app listens on. This is the port mapping the question asks for. The environment values DB_HOST, DB_PASSWORD and DB_NAME tell the app where the database is and how to log in. DB_HOST is db, because Docker Compose lets containers find each other by service name. The depends_on block with condition: service_healthy makes the web service wait until the db service is healthy. This is how the web service starts only after the database service.

The last block, volumes: db_data, declares the named volume so Docker creates and manages it.

## **Part 2: Commands, Their Use and the Meaning of the Output**

**Command 1: Build and start everything**

    docker compose up -d --build

Use: up creates the network, the volume and both containers in the right order. --build builds the web image from the Dockerfile. -d means detached, so the containers run in the background and the terminal stays free.

Output meaning: The build steps end with FINISHED. Then the lines show Image Built, Volume Created, Network Created, Container kabale-db Healthy and Container kabale-web Started. Healthy on kabale-db means MySQL passed its health check, and the web container only starts after that.

**Command 2: Check the running services**

    docker compose ps

Use: Lists the containers of this project and their state.

Output meaning: The NAME column shows kabale-db and kabale-web. The database STATUS shows Up with healthy, which means MySQL is ready. The PORTS column of the web service shows 0.0.0.0:80->5000/tcp, which proves host port 80 is mapped to container port 5000.

**Command 3: Test the web application**

    curl http://localhost

Use: Sends a request to host port 80, which Docker forwards to the web container.

Output meaning: The output is "Kabale University system is running. MySQL version: 8.0.46". This one line proves that the web container is running, port 80 is mapped correctly, and the web container connected to the MySQL container with the root password.

**Command 4: Confirm the volume exists**

    docker volume ls

Use: Lists all Docker volumes on the machine.

Output meaning: A line such as "local 01-docker-compose_db_data" appears. The word local is the driver, which means the data is stored on this machine. The name is the project folder name followed by db_data.

**Command 5: Inspect the volume**

    docker volume inspect 01-docker-compose_db_data

Use: Shows the details of the volume.

Output meaning: The Mountpoint field shows where Docker keeps the database files on the host. This is the data that survives when the container is removed.

**Command 6: Read the database logs**

    docker compose logs db

Use: Prints what the database service wrote to its log.

Output meaning: The line "ready for connections" means MySQL finished starting and accepts connections.

**Command 7: Check the database inside the container**

    docker exec -it kabale-db mysql -uroot -prootpass123 -e "SHOW DATABASES;"

Use: Runs a MySQL command inside the running db container.

Output meaning: The list includes kabale_db, which proves MYSQL_DATABASE worked and the root password variable was applied.

**Command 8: Prove the volume keeps data**

    docker exec -it kabale-db mysql -uroot -prootpass123 -e "USE kabale_db; CREATE TABLE students (id INT, name VARCHAR(50)); INSERT INTO students VALUES (1, 'Test Student');"
    docker compose down
    docker compose up -d
    sleep 20
    docker exec -it kabale-db mysql -uroot -prootpass123 -e "SELECT * FROM kabale_db.students;"

Use: Creates a table, removes the containers, starts them again and reads the table.

Output meaning: The row "1 Test Student" still appears even though the containers were removed. This is the proof that the volume keeps the data.

**Command 9: Stop and remove, keeping the data**

    docker compose down

Use: Stops and removes the containers and the network. The volume stays.

Output meaning: Lines say Removed for the containers and the network. The volume is not removed, so the data is safe.

## **Part 3: Answer to the Question**

**What is the purpose of a Docker volume?**

A Docker volume is a storage area created and managed by Docker that lives outside the container's own filesystem. A container's filesystem is temporary. When the container is deleted, everything written inside it is deleted too. A volume solves this by keeping the data on the host machine and attaching it to a folder inside the container. Its purposes are to keep data after a container stops, is removed or is rebuilt, to share data between containers, to make backups easy because the data is in one known place, and to give better performance for heavy file writing than the container layer.

**Why should the database service in this setup use one?**

A database exists to store data, and in the Kabale University system that data is student records, courses and results. Without a volume, MySQL writes its files inside the container. If the container is removed, recreated or updated to a new MySQL version, all that data is lost. With the volume db_data mounted at /var/lib/mysql, which is where MySQL stores its data files, the records survive all of those events. The container becomes disposable while the data stays safe. The volume also makes backups simple, because only one volume needs to be backed up.

## **Clean Up**

    docker compose down
