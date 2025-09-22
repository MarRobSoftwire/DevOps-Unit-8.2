# Use an official Python runtime as a parent image
FROM python:3.10-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements and install them if you have a requirements.txt (optional)
# For now, we can just install Flask directly
RUN pip install flask
RUN pip install boto3

# Copy the current directory contents into the container at /app
COPY . /app

# Expose the port on which the app runs
EXPOSE 5000

# Command to start the Flask app
CMD ["python", "app.py"]
