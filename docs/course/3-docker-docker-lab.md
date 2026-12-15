# Docker Lab (course material, Docker)

Source: 3_Docker/Docker_Lab.pptx

## Slide 1: Software Production Engineering
- Software Production Engineering
- Docker Lab Exercises

## Slide 2: Agenda
- Agenda
- Introduction to Docker Basics
- Installing and verifying Docker.
- Basic Docker commands for managing images and containers.
- Writing shell scripts for automation tasks.
- Containerized Development Environments
- Creating isolated user containers for secure lab environments.
- Setting up tools and configurations inside containers.
- Deploying Web Servers
- Configuring Apache2 and NGINX web servers in Docker containers.
- Accessing and verifying server functionality.
- Custom Docker Images
- Building custom images for specific applications (e.g., C program development).
- Pushing and verifying custom images on Docker Hub.

## Slide 3: Agenda
- Agenda
- Working with Docker Volumes
- Creating, mounting, and sharing Docker volumes across containers.
- Managing data persistence in containerized environments.
- Dockerfile Exercises
- Writing Dockerfiles for building custom images.
- Configuring Dockerfiles for specific development and runtime environments.
- Best practices for optimizing Dockerfiles.
- Docker Compose
- Setting up and scaling multi-container applications.
- Writing and managing docker-compose.yml files.
- Implementing microservices architectures using Docker Compose.
- Enabling live updates and scaling services dynamically.
- Mini Project
- Automating container and user account management.
- Developing and executing efficient Bash scripts.
- Implementing a complete microservices-based solution.

## Slide 5: Install in Ubuntu: apt-get install docker.io (Ref: https://docs.docker.com/engine/install/ubuntu/)
- Install in Ubuntu: apt-get install docker.io (Ref: https://docs.docker.com/engine/install/ubuntu/)
- Check docker service status: service docker status
- docker pull ubuntu - pull docker images from dockerhub
- docker images - List all the docker images
- Check: docker hub -https://hub.docker.com/
- Check image repositories:
- ex: $sudo cat /var/lib/docker/image/overlay2/repositories.json | python3 -mjson.tool
- $sudo docker inspect ubuntu /* Display low level information about image */
- Hands-On Lab Exercises: Docker Basics

## Slide 6: docker create ubuntu
- docker create ubuntu
- docker create --name test ubuntu
- docker create -i -t --name user1 ubuntu /bin/bash
- docker start user1
- docker attach user1
- docker stop user1
- $docker start ‑a ‑i user1 (it will start and attach)
- Hands-On Lab Exercises: Docker Basics

## Slide 7: Demo : create_100.sh; delete_100.sh; create_10.sh; start-10.sh
- Demo : create_100.sh; delete_100.sh; create_10.sh; start-10.sh
- docker stats /* Monitor Running Container like top command */
- docker stats <container name>
- docker logs <running container id>
- docker logs -f <running container id> /* Real Time */
- docker info
- docker history <image name>
- docker search <image name>
- Remove all the containers: docker rm $(docker ps -a -q)
- Remove docker images: docker rmi <id>
- Hands-On Lab Exercises: Docker Basics

## Slide 8: Copy file from host to docker viceversa:
- Copy file from host to docker viceversa:
- docker cp user.txt user1:<path>/user.txt (host to docker (user1))
- docker cp user1:user.txt /home/raju/user.txt (docker to host)
- Run Container as background process:
- docker run -d -it --name user3 ubuntu /bin/bash
- docker attach user3 (if you want to get access)
- Check Running Container information:
- /var/lib/docker/containers /* List all the running containers */
- Check log file for a specific container.
- Hands-On Lab Exercises: Docker Basics

## Slide 9: create user account : adduser user1
- create user account : adduser user1
- set password for user1
- create user1 as sudo user: usermod -aG sudo user1
- create user1 container
- Modify /home/user1/.profile file as:
- sudo docker start -a -i user1; exit
- ssh to <ip address> login as user1 and you will get user1 container shell.
- Hands-On Lab Exercises: Docker Basics

## Slide 10: run user1 docker container
- run user1 docker container
- apt-get update
- apt-get install -y apache2
- apt-get install -y apache2-utils
- apt-get install vim
- vim /var/www/html/index.html
- change line number 208:
- service apache2 start
- elinks <container ip address>
- Hands-On Lab Exercises: Docker Basics

## Slide 11: Execute webserver:
- Execute webserver:
- docker pull thangaraju/webserver_test
- docker run -i -t -p 9999:80 thangaraju/webserver_test /bin/bash
- service apache2 start
- Execute in a browser:
- <host ip address:9999>
- Hands-On Lab Exercises: Docker Basics

## Slide 12: Docker image creation and move to docker hub
- Docker image creation and move to docker hub
- docker commit -a <Author Name> <container id> <image name>
- docker tag <image id> <username/image name:latest>
- $docker commit -a "Thangaraju" <container id> <container image name>
- $docker tag <old name> <new name>
- ex: docker tag jenkins_slave iiitb/jenkins_slave:latest
- docker login (iiitb)
- docker push <username/image name>
- dockerhub.com - edit and verify
- Hands-On Lab Exercises: Docker Basics

## Slide 13: 1. Create docker volume
- 1. Create docker volume
- sudo docker volume create <volume_name>
- ex: sudo docker volume create devtest
- 2. List docker volume
- sudo docker volume list
- 3. Inspecting docker volume
- ex: sudo docker volume inspect devtest
- 4. Mounting docker volume:
- sudo docker run −−mount source=<name of volume>,destination=<path of a directory in container>,<readonly> <image_name>
- ex: sudo docker run −it −−mount source=devtest,destination=/usr/src/app/ ubuntu /bin/bash
- Hands-On Lab Exercises: Docker Basics

## Slide 14: After successful exection of the above command, you will get docker shell prompt
- After successful exection of the above command, you will get docker shell prompt
- cd /usr/src/app /* store all the files, which you want to keep it in the volume */
- ex: touch abc{1..100}.txt /* all 100 files will be stored in docker volume. */; exit.
- 5. Now any container can connect to the volume and access the 100 files.
- ex: sudo docker run −it −−name=container1 −−mount source=devtest,destination=/app ubuntu
- After successful execution of the above command, you will get docker shell prompt.
- cd /app; $ls /*you can see all the 100 files. so any container can connect the volume and access the files*/
- 6. Deleting docker volume:
- sudo docker rm <name of volume>
- ex: sudo docker volume rm devtest
- Hands-On Lab Exercises: Docker Basics

## Slide 15: Hands-On Lab Exercises: Docker Basics
- Hands-On Lab Exercises: Docker Basics
- You can also practice with the program: https://www.admin-magazine.com/Archive/2016/32/Outfitting-an-IT-training-environment-with-Docker-containers/(offset)/3

## Slide 17: Hello-World
- # Use an official Python runtime as a parent image
- FROM python:3.9-slim
- # Set the working directory to /app
- WORKDIR /app
- # Copy a "hello.py" file from your host into the container at /app
- COPY hello.py /app/hello.py
- # Run the "hello.py" script when the container launches
- CMD ["python", "hello.py"]
- Dockerfile
- # hello.py
- print("Hello, World! Welcome to Docker!")
- hello.py
- Explanation:
- FROM python:3.9-slim: Specifies the base image to use, in this case, a lightweight Python 3.9 image.
- WORKDIR /app: Sets the working directory inside the container to /app.
- COPY hello.py /app/hello.py: Copies the hello.py file from the host machine to /app/hello.py inside the container.
- CMD ["python", "hello.py"]: Defines the command to run the Python script (hello.py) when the container starts.

## Slide 19: Apache Webserver
- FROM ubuntu
- RUN apt update
- RUN apt install -y apache2
- RUN apt install -y apache2-utils
- RUN apt clean
- EXPOSE 80
- CMD ["apache2ctl", "-D", "FOREGROUND"]
- Dockerfile
- Explanation:
- FROM ubuntu: Specifies the base image as Ubuntu.
- RUN apt update: Updates the package list for the Ubuntu system.
- RUN apt install -y apache2: Installs the Apache2 web server.
- RUN apt install -y apache2-utils: Installs additional utilities for Apache2.
- RUN apt clean: Cleans up unnecessary files to reduce the image size.
- EXPOSE 80: Exposes port 80 for HTTP traffic.
- CMD ["apache2ctl", "-D", "FOREGROUND"]: Starts the Apache2 server in the foreground when the container is run.
- To come out from the command:
- Stop the running container
- Press ^c.

## Slide 20: Apache Webserver
- The warning message you're seeing is common when using Apache in a Docker container.
- It indicates that Apache couldn't determine the fully qualified domain name (FQDN) of the server and defaults to the container's IP address.
- This does not prevent Apache from running or serving requests, but you can suppress the message by setting the ServerName directive in the Apache configuration file.

## Slide 21: Apache Webserver
- Dockerfile1
- FROM ubuntu
- RUN apt update
- RUN apt install -y apache2
- RUN apt install -y apache2-utils
- RUN apt clean
- # Set the ServerName to localhost to suppress the warning
- RUN echo "ServerName localhost" >> /etc/apache2/apache2.conf
- EXPOSE 80
- CMD ["apache2ctl", "-D", "FOREGROUND"]

## Slide 22: Nginx Webserver
- # Use the official NGINX image as the base image
- FROM nginx:latest
- # Copy a custom index.html file into the container's default NGINX HTML directory
- COPY index.html /usr/share/nginx/html/
- # Expose port 80 for HTTP traffic
- EXPOSE 80
- <!DOCTYPE html>
- <html lang="en">
- <head>
- <meta charset="UTF-8">
- <meta name="viewport" content="width=device-width, initial-scale=1.0">
- <title>Hello World</title>
- </head>
- <body>
- <h1>Hello, World!</h1>
- <p>Welcome to the NGINX Docker container.</p>
- </body>
- </html>
- Dockerfile
- index.html
- Explanation of the Dockerfile:
- FROM nginx:latest: Specifies the base image for the container, which is the official NGINX image. It contains the NGINX web server pre-installed.
- COPY index.html /usr/share/nginx/html/: Copies the custom index.html file from your local directory to the default web server root directory inside the container (/usr/share/nginx/html/).
- EXPOSE 80: Declares that the container listens on port 80 for HTTP traffic, allowing it to serve web pages.

## Slide 24: Multi-Stage Build - C Application
- # Stage 1: Build the C application
- FROM gcc:latest AS build
- # Set the working directory inside the container
- WORKDIR /app
- # Copy the C source code into the container
- COPY hello.c .
- # Compile the C application as a static binary
- RUN gcc -static -o hello hello.c
- # Stage 2: Create a lightweight image
- FROM alpine:latest
- # Copy the compiled static binary from the previous stage
- COPY --from=build /app/hello /usr/local/bin/hello
- # Set the binary as the entry point
- ENTRYPOINT ["hello"]
- #include <stdio.h>
- int main() {
- printf("Hello, World from C in Docker!\n");
- return 0;
- }
- Explanation:
- Stage 1 (Build Stage):
- FROM gcc:latest AS build: Uses the GCC image to compile the C program.
- WORKDIR /app: Sets the working directory inside the container to /app.
- COPY hello.c .: Copies the hello.c file from the host into the container's /app directory.
- RUN gcc -static -o hello hello.c: Compiles the C source file (hello.c) into an executable binary (hello).
- Stage 2 (Lightweight Image):
- FROM alpine:latest: Starts a new lightweight image based on Alpine Linux.
- COPY --from=build /app/hello /usr/local/bin/hello: Copies the compiled hello binary from the build stage into the /usr/local/bin directory of the Alpine image.
- ENTRYPOINT ["hello"]: Sets the hello binary as the entry point, so it runs by default when the container starts.
- Dockerfile
- hello.c

## Slide 27: Installing Docker Compose
- Download Docker Compose Binary:
- sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
- Apply Execute Permissions: sudo chmod +x /usr/local/bin/docker-compose
- Create a Symbolic Link: sudo ln -s /usr/local/bin/docker-compose /usr/bin/docker-compose
- Verify Installation: docker-compose --version
- This command should display the installed Docker Compose version, confirming a successful installation.

## Slide 28: Docker Compose - Nginx web server
- <!DOCTYPE html>
- <html lang="en">
- <head>
- <meta charset="UTF-8">
- <meta name="viewport" content="width=device-width, initial-scale=1.0">
- <title>Welcome to Nginx</title>
- </head>
- <body>
- <h1>Hello, World from Nginx and Docker Compose!</h1>
- <p>Welcome to your first Docker Compose project.</p>
- </body>
- </html>
- version: '3.8'
- services:
- web:
- image: nginx:latest
- ports:
- # Map port 8080 on the host to port 80 in the container
- - "8080:80"
- volumes:
- # Bind custom HTML to the Nginx container
- - ./html:/usr/share/nginx/html
- docker-compose.yml
- ./html/index.html
- Explanation of docker-compose.yml
- version: '3.8': Specifies the Compose file format version.
- services:: Defines services, in this case, a single web service for Nginx.
- image: nginx:latest: Uses the latest official Nginx image from Docker Hub.
- ports:: Maps port 8080 on the host to port 80 in the container.
- volumes:: Binds the html directory on the host to the Nginx web root (/usr/share/nginx/html).

## Slide 29: Docker Compose - Nginx web server
- Run Docker Compose: Start the Nginx service: docker-compose up
- This pulls the official Nginx image if not already available.
- It maps port 8080 on your host machine to port 80 inside the container.
- The html directory is mounted as a volume, replacing Nginx's default HTML content.
- Open your browser and go to:
- http://localhost:8080
- 192.168.1.44 is the Guest VM

## Slide 30: Docker Compose - Nginx web server
- Stop the Service: When you're done, stop the running containers:
- docker-compose down

## Slide 31: Live Update
- When the Nginx web server is running, you can update its content live without restarting the service or Docker Compose.
- Simply modify the content in the index.html file and refresh your browser to see the changes immediately.
- This capability is a highly desirable feature for seamless product updates, enabling real-time content modifications without downtime.

## Slide 32: Dynamic Scaling
- version: '3.8'
- services:
- nginx:
- image: nginx:latest
- volumes:
- - ./html:/usr/share/nginx/html
- expose:
- - "80" # Exposes port 80 internally (no direct binding to host)
- loadbalancer:
- image: traefik:v2.8
- ports:
- - "8080:80" # Bind the load balancer to host port 8080
- command:
- - --providers.docker
- - --entrypoints.web.address=:80
- Key Features of This Setup
- Dynamic Scaling:
- Easily scale Nginx containers up or down without manual configuration.
- Real-Time Load Balancing:
- Traefik automatically detects and balances traffic among available Nginx instances.
- Live Content Updates:
- The volumes configuration allows live updates to the static content served by Nginx.
- 1. Compose File Version
- version: '3.8': Specifies the Docker Compose file format version.
- Purpose: Ensures compatibility between Docker Compose features and the Docker Engine. Version 3.8 is one of the latest, providing modern features like networks, volumes, and service dependencies.
- 2. Services: The services section defines the different components of your application. In this case, there are two services: nginx and loadbalancer.

## Slide 33: Dynamic Scaling
- 1. Compose File Version
- version: '3.8': Specifies the Docker Compose file format version.
- Purpose: Ensures compatibility between Docker Compose features and the Docker Engine. Version 3.8 is one of the latest, providing modern features like networks, volumes, and service dependencies.
- 2. Services: The services section defines the different components of your application. In this case, there are two services: nginx and loadbalancer.
- Key Features of This Setup
- Dynamic Scaling:
- Easily scale Nginx containers up or down without manual configuration.
- Real-Time Load Balancing:
- Traefik automatically detects and balances traffic among available Nginx instances.
- Live Content Updates:
- The volumes configuration allows live updates to the static content served by Nginx.

## Slide 34: Dynamic Scaling
- a. Nginx Service
- image: nginx:latest: Specifies the Docker image for this service. The nginx:latest image is the official Nginx web server image from Docker Hub. Purpose: Runs the Nginx server to serve static web content.
- volumes: Maps a local directory (./html) to a directory inside the container (/usr/share/nginx/html), which is the default location where Nginx serves its web content.
- Purpose: Allows you to edit files in the html folder on your host system and see the changes live in the container.
- Example: If ./html/index.html exists on the host, it will replace the container’s default index.html.
- expose: Exposes port 80 internally within the Docker network but does not bind it to the host machine.
- Purpose: Makes the service accessible to other containers in the same Docker network, such as the loadbalancer service.
- Difference from ports:
- expose is for inter-container communication.
- ports binds the container's port to a port on the host machine.

## Slide 35: Dynamic Scaling
- b. Load Balancer (Traefik Service)
- image: traefik:v2.8: Specifies the Traefik image (version 2.8). Traefik is a modern reverse proxy and load balancer.
- Purpose: Acts as a load balancer, distributing traffic among the Nginx containers.
- ports: Maps port 8080 on the host machine to port 80 in the Traefik container.
- Purpose: Allows external users to access the load balancer at http://localhost:8080.
- command: Provides additional configuration to Traefik when the container starts:
- --providers.docker:
- Enables Traefik to automatically detect and configure services running in Docker.
- This makes it easy to load balance multiple Nginx containers dynamically.
- --entrypoints.web.address=:80:
- Configures Traefik to listen for incoming HTTP traffic on port 80 internally (within the Docker network).

## Slide 36: How the Setup Works
- Network Communication:
- Both the nginx and loadbalancer services run in the same Docker network (default network created by Compose).
- The loadbalancer (Traefik) service can communicate with the nginx service because of the expose directive in the Nginx configuration.
- Load Balancer (Traefik):
- Traefik listens on port 80 within the Docker network and routes traffic to all available Nginx instances (if scaled up).
- The load balancer is bound to host port 8080, so external users access it via http://localhost:8080.
- Scaling:
- You can scale the Nginx service dynamically using the --scale option:
- docker-compose up --scale nginx=3 -d
- Traefik automatically detects and balances traffic across the scaled instances.
- Static Content:
- The ./html folder on the host contains the static files (e.g., index.html) served by the Nginx server.
- Any changes to the html directory are reflected in real-time without restarting the services.

## Slide 38: A Simple Microservices Implementation
- microservices/
- ├── docker-compose.yml
- ├── frontend/
- │ ├── Dockerfile
- │ ├── app.py
- │ ├── requirements.txt
- ├── addition/
- │ ├── Dockerfile
- │ ├── app.py
- │ ├── requirements.txt
- └── multiplication/
- ├── Dockerfile
- ├── app.py
- ├── requirements.txt
- Directory Structure
- version: '3.8'
- services:
- frontend:
- build: ./frontend
- ports:
- - "5000:5000"
- depends_on:
- - addition
- - multiplication
- networks:
- - app-network
- addition:
- build: ./addition
- networks:
- - app-network
- multiplication:
- build: ./multiplication
- networks:
- - app-network
- networks:
- app-network:
- driver: bridge
- docker-compose.yml
- This docker-compose.yml file defines a simple microservices architecture with three services: frontend, addition, and multiplication.
- Version: version: '3.8' - Specifies the Docker Compose file format version. Version 3.8 is commonly used and supports advanced features like networks and build contexts.
- Services
- 1. frontend
- build: ./frontend: Specifies the location of the frontend service's Dockerfile in the ./frontend directory.
- ports: "5000:5000": Maps port 5000 of the container to port 5000 on the host machine, allowing you to access the frontend service at http://localhost:5000.
- depends_on: Indicates that the frontend service depends on the addition and multiplication services, ensuring they are started before the frontend service.
- networks: app-network: Attaches the service to the custom network app-network to enable communication with other services.
- 2. addition
- build: ./addition: Specifies the Dockerfile for the addition service is located in the ./addition directory.
- networks: app-network: Connects this service to the app-network.
- 3. multiplication
- build: ./multiplication: Indicates the multiplication service's Dockerfile is in the ./multiplication directory.
- networks: app-network: Also uses the shared app-network for communication.
- Networks
- app-network
- driver: bridge: Defines a bridge network that allows all three services to communicate internally without exposing additional ports to the host. The bridge driver is the default for Docker Compose.
- This setup defines: A frontend service that interacts with the addition and multiplication services.
- Both backend services (addition and multiplication) are isolated in a private app-network but accessible to the frontend.
- This is a minimal example of a microservices architecture where each service can be independently built and scaled.

## Slide 39: Frontend
- from flask import Flask, request, jsonify
- import requests
- app = Flask(__name__)
- @app.route("/")
- def home():
- return "<h1>Arithmetic Microservices</h1><p>Use /add or /multiply endpoints with 'a' and 'b' as query parameters.</p>"
- @app.route("/add")
- def add():
- a = request.args.get("a", type=int)
- b = request.args.get("b", type=int)
- response = requests.get(f"http://addition:5001/add?a={a}&b={b}")
- return jsonify(response.json())
- @app.route("/multiply")
- def multiply():
- a = request.args.get("a", type=int)
- b = request.args.get("b", type=int)
- response = requests.get(f"http://multiplication:5002/multiply?a={a}&b={b}")
- return jsonify(response.json())
- if __name__ == "__main__":
- app.run(host="0.0.0.0", port=5000)
- flask
- requests
- FROM python:3.9-slim
- WORKDIR /app
- COPY requirements.txt requirements.txt
- RUN pip install -r requirements.txt
- COPY . .
- CMD ["python", "app.py"]
- frontend/app.py
- frontend/Dockerfile
- frontend/requirements.txt
- This is a Dockerfile used to containerize a Python application.
- Specifies the base image as a lightweight version of Python 3.9.
- Sets the working directory inside the container to /app.
- Copies the requirements.txt file from the host machine into the container at /app/requirements.txt.
- Installs the Python dependencies listed in requirements.txt using pip.
- Copies the entire contents of the current directory (on the host machine) into the /app directory in the container.
- Defines the command to be executed when the container starts:
- This Dockerfile creates a lightweight container for running a Python application with dependencies specified in requirements.txt.
- It is commonly used for Flask, FastAPI, or other Python-based web applications.

## Slide 40: Frontend/app.py
- This Python script is a Flask-based microservice that serves as the frontend for an arithmetic microservices system.
- Imports
- Flask: Used to create the web application.
- request: Access query parameters from HTTP requests.
- jsonify: Converts Python objects to JSON responses.
- requests: Used to make HTTP requests to backend services (addition and multiplication).
- Flask Application
- 1. home Route (/)
- Displays a welcome message and usage instructions when accessed at the root URL (http://localhost:5000/).
- HTML response guides users to use /add or /multiply endpoints with query parameters a and b.
- 2. /add Route
- Purpose: Handles addition requests.
- Workflow:
- Retrieves query parameters a and b from the URL.
- Sends an HTTP GET request to the addition service at http://addition:5001/add with the same parameters.
- Returns the JSON response from the addition service.

## Slide 41: Frontend/app.py
- 3. /multiply Route
- Purpose: Handles multiplication requests.
- Workflow:
- Retrieves query parameters a and b from the URL.
- Sends an HTTP GET request to the multiplication service at http://multiplication:5002/multiply with the same parameters.
- Returns the JSON response from the multiplication service.
- Backend Service Integration: The script assumes the backend services (addition and multiplication) are running on addition:5001 and multiplication:5002 respectively, which are accessible because all services are on the same Docker network.
- Running the Application: app.run(host="0.0.0.0", port=5000):
- Runs the Flask app on host 0.0.0.0 (accessible externally) at port 5000.
- The frontend acts as a proxy between users and the backend microservices:
- Users send requests to /add or /multiply.
- The frontend relays these requests to the corresponding backend service.
- Results are sent back to the user in JSON format.

## Slide 42: Addition / Multiplication
- FROM python:3.9-slim
- WORKDIR /app
- COPY requirements.txt requirements.txt
- RUN pip install -r requirements.txt
- COPY . .
- CMD ["python", "app.py"]
- flask
- from flask import Flask, request, jsonify
- app = Flask(__name__)
- @app.route("/add")
- def add():
- a = request.args.get("a", type=int)
- b = request.args.get("b", type=int)
- return jsonify({"result": a + b})
- if __name__ == "__main__":
- app.run(host="0.0.0.0", port=5001)
- FROM python:3.9-slim
- WORKDIR /app
- COPY requirements.txt requirements.txt
- RUN pip install -r requirements.txt
- COPY . .
- CMD ["python", "app.py"]
- from flask import Flask, request, jsonify
- app = Flask(__name__)
- @app.route("/multiply")
- def multiply():
- a = request.args.get("a", type=int)
- b = request.args.get("b", type=int)
- return jsonify({"result": a * b})
- if __name__ == "__main__":
- app.run(host="0.0.0.0", port=5002)
- addition/app.py
- addition/Dockerfile
- multiplication/Dockerfile
- multiplication/Dockerfile
- requirements.txt

## Slide 43: Addition/app.py
- This is a simple Flask application that provides a web service to perform addition.
- 1. from flask import Flask, request, jsonify
- 2. app = Flask(__name__): Creates a Flask application instance, which acts as the central object for the web app.
- 3. @app.route("/add"): Defines a route for the /add endpoint. When a client accesses /add, the add() function will handle the request.
- 4. def add(): The function that performs the addition operation:
- a = request.args.get("a", type=int): Retrieves the query parameter a from the request URL and converts it to an integer using type=int.
- b = request.args.get("b", type=int): Retrieves the query parameter b from the request URL and converts it to an integer.
- return jsonify({"result": a + b}): Computes the sum of a and b. Returns a JSON object containing the result, e.g., {"result": 5}.
- 5. if __name__ == "__main__": Ensures the application runs only if executed directly (not imported as a module).
- 6. app.run(host="0.0.0.0", port=5001)
- Starts the Flask web server:
- host="0.0.0.0": Makes the server accessible on all network interfaces.
- port=5001: Runs the server on port 5001.
- This Flask application provides a simple addition service. Users send two numbers (a and b) as query parameters, and the server responds with their sum in JSON format.

## Slide 45: Hello-World
- IMAGE: The Docker image used to create the container: microservices-frontend, microservices-multiplication, microservices-addition, moby/buildkit:buildx-stable-1
- COMMAND: The command executed when the container starts.
- "python app.py" (starting a Python application)
- "buildkitd --allow-i..." (part of Docker BuildKit functionality)
- PORTS: Displays the port mappings for containers.
- 0.0.0.0:5000->5000/tcp, :::5000->5000/tcp: This maps port 5000 of the host machine to port 5000 of the container.
- NAMES: Docker assigns a name to each container: microservices-frontend-1, microservices-multiplication-1, microservices-addition-1, buildx_buildkit_mybuilder40
- Key Observations:
- You are running multiple containers based on different microservices (frontend, multiplication, addition).
- All containers are currently "Up" and active.
- One of the containers (buildx_buildkit_mybuilder40) is related to Docker BuildKit, likely for advanced builds.
- If you want further details about any specific container, you can run: docker inspect <CONTAINER_ID>

## Slide 46: Hello-World
- How It Works
- Frontend:
- Receives user input via query parameters.
- Calls either the Addition or Multiplication service based on the endpoint (/add or /multiply).
- Addition/Multiplication Service:
- Performs addition/multiplication of two numbers (a + b)/(a * b) and returns the result.
- Simple and easy to understand.
- Demonstrates inter-service communication in a microservices architecture.
- Useful for hands-on learning and further extension.

## Slide 47: Docker Compose Commands
- docker-compose build: Builds or rebuilds services defined in the docker-compose.yml file.
- docker-compose start: Starts existing containers for a service.
- docker-compose stop: Stops running containers without removing them.
- docker-compose restart: Stops and then starts the containers.
- docker-compose pause: Pauses running containers for a service.
- docker-compose unpause: Unpauses paused containers for a service.
- docker-compose ps: Lists containers.
- docker-compose pull: Pulls images for services.
- docker-compose rm: Removes stopped containers.
- docker-compose config: Validates and views the composed configuration.
