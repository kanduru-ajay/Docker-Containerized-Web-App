# Use a lightweight official Python runtime as the base image
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Copy only requirements first to leverage Docker layer caching
COPY requirements.txt .

# Install dependencies without caching pip packages to keep the image small
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application source code into the container
COPY . .

# Document the port the Flask app listens on
EXPOSE 5000

# Define the command to run the application when the container starts
CMD ["python", "app.py"]
