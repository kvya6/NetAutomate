# NetAutomate - "Who Is Home?" Network Discovery Scanner

## 📌 Project Overview
NetAutomate is a Python-based network reconnaissance tool designed to automate device discovery and performance auditing. By utilizing **raw socket programming** via the **Scapy** library, the system identifies active devices on a local subnet, measures their connection latency, and audits open ports for security vulnerabilities.

## 🚀 Key Features
* **Automated Device Discovery:** Utilizes ARP (Address Resolution Protocol) to map active IP addresses to physical MAC addresses.
* **Performance Monitoring:** Implements ICMP-based latency tracking to measure network response times in milliseconds.
* **Security Auditing:** Features a TCP SYN port scanner to identify open services (e.g., HTTP on Port 80) and potential unencrypted data risks.
* **Data Intelligence:** Uses **Pandas** to aggregate network data into structured DataFrames and export them to CSV reports.
* **Virtualization:** Containerized with **Docker** to ensure consistent performance across different virtualized environments.

## 🛠️ Tech Stack
* **Language:** Python
* **Network Library:** Scapy
* **Data Processing:** Pandas
* **Containerization:** Docker
* **Protocols:** TCP/IP, ARP, ICMP

## 📥 Installation & Setup

### 1. Prerequisites
* **Python 3.10+**
* **Npcap (Windows):** Required for raw packet access. Install from [npcap.com](https://npcap.com/) with "WinPcap API-compatible Mode" enabled.

### 2. Environment Setup
```bash
# Clone the repository
git clone [https://github.com/kvya6/NetAutomate.git](https://github.com/kvya6/NetAutomate.git)
cd NetAutomate

# Create a virtual environment
python -m venv .venv
# Activate on Windows: .venv\Scripts\activate
# Activate on Linux/Mac: source .venv/bin/activate

# Install dependencies
pip install scapy pandas
