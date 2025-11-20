# Use official Python image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy all files
COPY . .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose port
EXPOSE 5000

# Run API using production server
#CMD ["python", "app.py"]

# Run Flask in production mode using Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]