# Dockerfile

# Use the official Python image as base (choose a specific version for stability)
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements.txt file to the working directory
COPY requirements.txt .

# Install all Python dependencies specified in requirements.txt
# Use --no-cache-dir to reduce the final image size
RUN pip install --no-cache-dir -r requirements.txt

# Copy all project files (scripts) to the working directory
# Assuming that generator.py and validator.py are in the same folder
COPY synthetic_data_generator.py .
COPY synthetic_data_validator.py .
COPY sdv_generator.py .
COPY main.py .

# Default command to run the data generator when the container starts
# This generates the CSV file
CMD ["python", "synthetic_data_generator.py"]

