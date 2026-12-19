# Docker Containerised Web Application

## Project Overview

This project demonstrates how to containerise a small Python Flask web application using Docker.

Docker allows developers to package an application along with its dependencies into a container. This helps the application run consistently across different environments.

The main objective of this project is to understand Docker images, containers, Dockerfiles, and basic container management commands.

## Objectives

- Understand the basics of Docker and containerisation.
- Create a simple Python Flask web application.
- Write a Dockerfile to package the application.
- Build a Docker image.
- Run the application inside a Docker container.
- Use a `.dockerignore` file to exclude unnecessary files.
- Access the containerised application through a web browser.

## Technologies Used

- Python 3
- Flask
- Docker
- HTML
- Visual Studio Code

## Project Structure

```text
Docker-Containerized-Web-App/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## Application Code

The application uses Python Flask to display a simple welcome message.

**app.py**

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to My Docker Application!</h1>
    <p>This web application is running inside a Docker container.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

**requirements.txt**

```text
Flask
```

## Dockerfile

Create a file named `Dockerfile` without any file extension.

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

## Explanation of Each Dockerfile Instruction

| Docker instruction | Explanation |
|---|---|
| `FROM python:3.12-slim` | Uses a lightweight Python 3.12 base image. |
| `WORKDIR /app` | Sets `/app` as the working directory inside the container. |
| `COPY requirements.txt .` | Copies the requirements file into the container. |
| `RUN pip install --no-cache-dir -r requirements.txt` | Installs Flask and avoids storing the pip download cache. |
| `COPY . .` | Copies the application files into the container. |
| `EXPOSE 5000` | Documents that the application listens on port 5000. |
| `CMD ["python", "app.py"]` | Starts the Flask application when the container runs. |

## .dockerignore File

Create a `.dockerignore` file to prevent unnecessary files from being included in the Docker build context.

```text
__pycache__/
*.pyc
.venv/
venv/
.git/
.gitignore
.env
```

## Steps to Build and Run the Docker Container

### Step 1: Check Docker Installation

Open your terminal and execute:

```bash
docker --version
```

This checks whether Docker is installed.

### Step 2: Build the Docker Image

Navigate to the project folder and run:

```bash
docker build -t my-docker-web-app .
```

This creates a Docker image named `my-docker-web-app`.

### Step 3: Check the Docker Image

```bash
docker images
```

This displays the Docker images available on your computer.

### Step 4: Run the Docker Container

```bash
docker run -d -p 5000:5000 --name my-web-container my-docker-web-app
```

This starts the container in the background and maps port 5000 on your computer to port 5000 inside the container.

### Step 5: Open the Application

Open your web browser and visit:

```text
http://localhost:5000
```

You should see:

**Welcome to My Docker Application!**

This web application is running inside a Docker container.

### Step 6: Check Running Containers

```bash
docker ps
```

This displays currently running Docker containers.

### Step 7: Stop the Container

```bash
docker stop my-web-container
```

This stops the running container.

### Step 8: Remove the Container

```bash
docker rm my-web-container
```

This removes the stopped container.

## Expected Output

When the application runs successfully, the browser should display:

- Welcome to My Docker Application!
- This web application is running inside a Docker container.

Add your actual screenshots to the repository to demonstrate:

1. Docker image built successfully.
2. Docker container running.
3. Web application opened in the browser.
4. Docker container listed using `docker ps`.

## What I Learned

Through this project, I learned:

- What Docker is and why containerisation is useful.
- How Docker images and containers work.
- How to create and configure a Dockerfile.
- How to build and run a Docker image.
- How to use `.dockerignore`.
- How to map container ports to local machine ports.
- How to manage Docker containers using basic commands.

## Conclusion

This project demonstrates the basic process of containerising a Python Flask web application using Docker. It provides practical experience with Dockerfiles, image creation, container execution, and accessing a web application running inside a container.

## Author

**K Ajay**

## Star

If you like this repository please hit with a star!!

**Project:** Containerise an App with Docker  
**Domain:** Cloud Computing  
**Task:** Workora Cloud Computing Task 4
