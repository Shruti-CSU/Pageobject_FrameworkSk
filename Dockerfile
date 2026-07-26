# Use Python slim image
FROM python:3.10-slim

WORKDIR /app

# Copy project files
COPY . /app

# Install Python dependencies
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Default command: run pytest
CMD ["pytest", "-v"]