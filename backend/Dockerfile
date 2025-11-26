# Use Python 3.11 slim image
FROM python:3.11-slim

# Avoid writing pyc files and enable stdout/stderr logging
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set working directory in container
WORKDIR /app

# Install system dependencies (PostgreSQL client & OCR tools)
RUN apt-get update && apt-get install -y libpq-dev build-essential tesseract-ocr poppler-utils

# Copy requirements.txt and install Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the Django project
COPY . .

# Default command to run the app
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
