
# Use Python image
FROM python:3.12-slim

# Set working directory inside container
WORKDIR /app

# Prevent Python from creating cache files
ENV PYTHONDONTWRITEBYTECODE=1

# Show Python output immediately
ENV PYTHONUNBUFFERED=1

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .
RUN python manage.py collectstatic --noinput

# Start Django development server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
