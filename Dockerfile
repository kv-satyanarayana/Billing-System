
# 1. Select the Python environment
FROM python:3.12-slim

# 2. Set the working directory
WORKDIR /app

# 3. Copy the Python application
COPY main.py .

# 4. Execute the billing application
CMD ["python", "main.py"]
