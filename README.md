# Python Scripting Tasks

## Project Overview

This project contains two simple Python scripts developed as part of a scripting assignment.

The scripts are designed to monitor basic system resources and check application availability.

## Technologies Used

- Python 3
- Linux (Ubuntu)
- psutil
- Git

## Project Structure

```text
accuknox-scripting-tasks/
│
├── system_health.py
├── app_health.py
├── README.md
└── .gitignore
```

## Task 1: System Health Monitoring

### Description

The System Health Monitoring script checks the basic resource usage of a Linux system.

It monitors:

- CPU usage
- Memory usage
- Disk usage

The script displays the usage percentages and checks whether any resource exceeds 80%.

- If any resource exceeds 80%, it displays `WARNING`.
- Otherwise, it displays `HEALTHY`.

### Run the Script

```bash
python system_health.py
```

### Sample Output

```text
System Health Report
--------------------
CPU Usage: 0.0 %
Memory Usage: 22.0 %
Disk Usage: 0.7 %
Status: HEALTHY
```

*Note: The values shown above are example results from a test run. Actual values depend on system usage.*

## Task 2: Application Health Checker

### Description

The Application Health Checker checks whether a website or application is reachable.

It uses Python's built-in `urllib.request` library to send an HTTP request and check the response.

The script displays:

- Website URL
- HTTP status code
- Application status (UP or DOWN)

A successful HTTP response indicates that the application is reachable.

### Run the Script

```bash
python app_health.py
```

### Sample Output

```text
Application Health Checker
--------------------------
Website: https://www.google.com
Status Code: 200
Application is UP
```

## Requirements

- Python 3
- pip
- psutil library (for System Health Monitoring)
- Internet connection (for checking an online website)

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ParvathiSKallanagoudar/accuknox-scripting-tasks.git
cd accuknox-scripting-tasks
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 3. Activate the Virtual Environment

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install psutil
```

### 5. Run the Scripts

Run the system monitoring script:

```bash
python system_health.py
```

Run the application health checker:

```bash
python app_health.py
```

## Learning Outcomes

Through these tasks, I learned:

- How to use Python for basic system monitoring.
- How to check CPU, memory and disk usage using the psutil library.
- How to use Python's built-in libraries to check website availability.
- How to handle connection errors using try-except.
- How to create and use a Python virtual environment.

## Author

**Parvathi S. Kallanagoudar**

GitHub: https://github.com/ParvathiSKallanagoudar
