# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . .

# Install dependencies
# We install the package itself in editable mode or just installs dependencies
RUN pip install --no-cache-dir .

# Expose port (Render uses 10000 by default, but we'll use PORT env var)
EXPOSE 10000

# Run the application using Gunicorn for production
CMD gunicorn --bind 0.0.0.0:${PORT:-10000} "translator.web:create_app()"
