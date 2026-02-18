# Use a light version of Python
FROM python:3.10-slim

# Install system dependencies for Scapy and Network tools
RUN apt-get update && apt-get install -y \
    tcpdump \
    libpcap-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy the requirements file and install libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your Python script
COPY . .

# Run the scanner
ENTRYPOINT ["python", "simple_scan.py"]