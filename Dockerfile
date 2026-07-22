# Use an official, lightweight Python base image
FROM python:3.11-slim

# Prevent Python from writing .pyc files to disk
ENV PYTHONDONTWRITEBYTECODE=1

# Prevent Python from buffering stdout and stderr (critical for streaming bot logs)
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

# Copy only the dependencies file first to leverage Docker layer caching
COPY requirements.txt .

# Install dependencies without saving the pip cache to minimize image size
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code to the container
COPY . .

# Specify the command to run your bot (replace main.py with your entry point file)
CMD ["python", "main.py"]
