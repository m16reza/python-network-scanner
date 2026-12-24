<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:050816,50:123C69,100:6C63FF&height=180&section=header&text=NETWORK%20SCANNER&fontSize=38&fontColor=ffffff" width="100%"/>

# 🌐 Python Network Scanner

### 🔍 A Simple TCP Port Scanner Built with Python

<img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Network-TCP-green?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Status-Educational-informational?style=for-the-badge"/>

</div>

---

## 📌 About The Project

Python Network Scanner is a lightweight command-line tool written in Python.
It checks selected TCP ports on a target system and reports ports that accept
connections. It is designed to demonstrate basic networking concepts and
Python socket programming.

## ✨ Features

- TCP port scanning
- Hostname-to-IPv4 resolution
- Detection of open TCP ports
- Basic common-service labels
- Concurrent scanning with `ThreadPoolExecutor`
- Configurable connection timeout and worker count
- No third-party Python packages required

## 🛠️ Technologies

- Python 3
- `socket` — TCP connection testing
- `concurrent.futures` — concurrent tasks
- `argparse` — command-line arguments
- `datetime` — scan timestamps

## 📂 Project Structure

```text
python-network-scanner/
├── network_scanner.py
├── README.md
└── .gitignore
```

## ⚙️ Requirements & Installation

- Python 3.8 or newer
- No external dependencies

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/python-network-scanner.git
cd python-network-scanner
```

## 🚀 Usage

Scan the common ports on your own machine:

```bash
python network_scanner.py 127.0.0.1
```

Scan selected ports:

```bash
python network_scanner.py 127.0.0.1 --ports 22,80,443
```

Set a connection timeout (seconds):

```bash
python network_scanner.py 127.0.0.1 --timeout 2
```

Set the maximum number of concurrent workers:

```bash
python network_scanner.py 127.0.0.1 --workers 10
```

Combine options:

```bash
python network_scanner.py 127.0.0.1 --ports 22,80,443 --timeout 1.5 --workers 10
```

## 📊 Example Output

The following is illustrative; your results will depend on services running
on the target and your network environment.

```text
=======================================================
          PYTHON NETWORK SCANNER
          Network Security Tool
=======================================================
Target Host : 127.0.0.1
Target IP   : 127.0.0.1
-------------------------------------------------------

SCAN RESULTS
----------------------------------------
PORT        STATE          SERVICE
----------------------------------------
22          OPEN           SSH
80          OPEN           HTTP
443         OPEN           HTTPS
----------------------------------------
Total Ports Checked : 3
Open Ports Found    : 3
```

## 🧠 Networking Concepts

- **IP address:** identifies a host on an IP network.
- **TCP:** a connection-oriented transport protocol.
- **Port:** identifies an application endpoint on a host.
- **Socket:** a programming interface for network communication.
- **Open TCP port:** a port that accepted the scanner's connection attempt.

## ⚠️ Responsible Use

This project is for learning and authorized network troubleshooting only.
Only scan devices and networks that you own or have explicit permission to test.
A result showing a port as open does not identify every detail of the service
or prove that the service is vulnerable.

## 👨‍💻 Author

**YOUR NAME**

GitHub: https://github.com/YOUR_USERNAME

---

<div align="center">

### 🚀 Learn • Build • Secure

</div>
