# Containerise a Web App with Docker

A lightweight Python Flask web application containerised using Docker as part of cloud engineering practice.

## Project Structure

```text
docker-web-app-lab/
├── app.py              # Small Flask web application
├── requirements.txt    # Python dependencies
├── Dockerfile          # Instructions to build the Docker image
├── .dockerignore       # Files excluded from the Docker build context
└── README.md           # Documentation & line-by-line Dockerfile explanation
```

## Line-by-Line Dockerfile Explanation

| Line | Instruction | Explanation |
| :--- | :--- | :--- |
| 1 | `FROM python:3.12-slim` | Uses the official slim Python 3.12 base image to keep the final image size small and secure. |
| 2 | `WORKDIR /app` | Sets `/app` as the active working directory inside the container for all following instructions. |
| 3 | `COPY requirements.txt .` | Copies only `requirements.txt` first so Docker can cache installed dependencies if only app code changes. |
| 4 | `RUN pip install --no-cache-dir -r requirements.txt` | Installs Python dependencies without saving pip cache files, reducing the overall image size. |
| 5 | `COPY . .` | Copies the remaining application files (respecting `.dockerignore`) into `/app` inside the container. |
| 6 | `EXPOSE 5000` | Informs Docker that the application inside the container listens on port `5000`. |
| 7 | `CMD ["python", "app.py"]` | Sets the default command executed when a container starts from this image. |

## Why `.dockerignore`?

The `.dockerignore` file prevents unnecessary files (such as `.git/`, `venv/`, `__pycache__/`, and `README.md`) from being copied into the Docker build context. This makes builds faster and keeps the final container image smaller and cleaner.

## How to Build and Run

1. **Build the Docker image:**
   ```bash
   docker build -t my-flask-docker-app .
   ```

2. **Run the container:**
   ```bash
   docker run -d -p 5000:5000 --name flask-demo my-flask-docker-app
   ```

3. **Open in your browser:**
   Visit [http://localhost:5000](http://localhost:5000)

4. **Check running containers & image size:**
   ```bash
   docker ps
   docker images my-flask-docker-app
   ```

5. **Stop and remove the container:**
   ```bash
   docker stop flask-demo && docker rm flask-demo
   ```
