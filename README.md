# NetAutomate - Automated Network Performance & Security Scanner

## 📌 Project Description
**NetAutomate** is a Python-based tool designed to automate network traffic analysis and vulnerability scanning, directly addressing network engineering workflows. It utilizes **raw socket programming** and **Scapy** to capture TCP/IP packets, analyze protocol distribution, and detect unencrypted data. The project also includes automated port scanning and latency monitoring, containerized with **Docker** to ensure consistent performance across virtualized environments.

## 🛠️ Tech Stack
* **Language:** Python
* **Libraries:** Scapy, Pandas
* **Protocols:** TCP/IP, ARP, ICMP
* **DevOps:** Docker
* **Environment:** Linux Shell

## 🚀 Key Features
* **ARP Network Discovery:** Scans local subnets (e.g., 172.20.10.0/28) to identify active devices and map IP to MAC addresses.
* **Latency Monitoring:** Measures network performance by calculating RTT (Round Trip Time) via ICMP echo requests.
* **Security Auditing:** Performs automated TCP SYN scanning on common ports (80, 443, 22) to detect potential vulnerabilities.
* **Data Reporting:** Uses Pandas to structure results and export them to a professional CSV format.



## 📥 Installation

### 1. Prerequisites
* **Python 3.10+**
* **Npcap (Windows Only):** Must be installed in "WinPcap API-compatible Mode" to allow raw socket access.

### 2. Setup
```bash
# Clone the repository

# Install dependencies
pip install scapy pandas
