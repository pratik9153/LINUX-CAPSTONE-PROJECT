# Linux-Based Administration Toolkit

A Python-based command-line toolkit designed to automate common Linux system administration, monitoring, and management operations through a menu-driven interface.

## Overview

The Linux-Based Administration Toolkit provides a centralized interface for monitoring system resources and performing common administrative operations. It combines system monitoring, process management, network monitoring, service management, log analysis, file management, resource alerts, and automated report generation.

The project was initially developed using **Visual Studio Code on Windows** and subsequently executed in **Ubuntu 24.04.1 LTS through WSL 2** using a separate Linux virtual environment.

## Features

### 1. System Monitoring
- Display operating system information.
- Monitor CPU usage and processor cores.
- Monitor RAM and swap memory usage.

### 2. Disk Management
- Monitor disk space and usage.
- Display disk partitions.
- Generate disk usage summaries.
- Identify high and critical disk utilization.

### 3. Process Management
- Display running processes.
- Search processes by name.
- Terminate processes using their PID with confirmation.

### 4. Network Monitoring
- Display hostname and network interfaces.
- Check internet connectivity.
- Check host reachability.
- Display network traffic statistics.

### 5. Service Management
- Check service status.
- Start and stop services.
- Restart services.
- Enable services at system startup.
- List active services.

### 6. Log Management
- View recent system logs.
- View error and warning logs.
- Search system logs using keywords.
- Save system logs to files.

### 7. File Management
- List directory contents.
- Create files and directories.
- View file information.
- Delete files and empty directories.
- Search files by name.

### 8. Resource Monitoring and Alerts
- Monitor CPU, RAM, and disk utilization.
- Generate alerts based on configurable thresholds.
- Perform continuous resource monitoring.

### 9. Automated Reporting
- Generate system health reports.
- Collect system and resource information.
- Save timestamped reports in the reports directory.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| psutil | System and resource monitoring |
| pytest | Testing framework |
| Linux / Ubuntu | Execution environment |
| systemctl | Linux service management |
| journalctl | System log management |
| JSON | Configuration management |
| Git & GitHub | Version control |

## Project Structure

```text
LINUX-CAPSTONE-PROJECT/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── config/
│   └── config.json
│
├── modules/
│   ├── system_monitor.py
│   ├── disk_manager.py
│   ├── process_manager.py
│   ├── network_monitor.py
│   ├── service_manager.py
│   ├── log_manager.py
│   └── file_manager.py
│
├── utils/
│   ├── alerts.py
│   └── report_generator.py
│
├── tests/
│   ├── test_system_monitor.py
│   └── test_disk_manager.py
│
├── logs/
└── reports/
```

## Installation and Setup

### Prerequisites

- Python 3.12 or later
- Ubuntu Linux 24.04 LTS (or compatible Linux distribution)
- Git
- pip and Python virtual environment support

### Step 1: Clone the Repository

```bash
git clone https://github.com/pratik9153/LINUX-CAPSTONE-PROJECT.git
```

### Step 2: Navigate to the Project

```bash
cd LINUX-CAPSTONE-PROJECT
```

### Step 3: Create a Virtual Environment

```bash
python3 -m venv linux_env
```

### Step 4: Activate the Environment

```bash
source linux_env/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python3 main.py
```

## Configuration

The application uses `config/config.json` to configure resource monitoring thresholds and the monitoring interval.

```json
{
    "cpu_threshold": 80,
    "memory_threshold": 85,
    "disk_threshold": 80,
    "monitor_interval": 5
}
```

| Parameter | Default Value | Description |
|---|---:|---|
| CPU Threshold | 80% | CPU usage alert threshold |
| Memory Threshold | 85% | RAM usage alert threshold |
| Disk Threshold | 80% | Disk usage alert threshold |
| Monitor Interval | 5 seconds | Continuous monitoring interval |

## Testing

The project includes pytest test cases for selected system monitoring and disk management functions.

Run the tests using:

```bash
python -m pytest tests/ -v
```

## Linux Environment Notes

- Service management uses `systemctl` and requires a Linux environment with systemd support.
- Log management uses `journalctl` and requires access to the system journal.
- Some service operations require administrator authorization.
- WSL 2 may require systemd to be enabled for service and journal functionality.
- Run individual privileged operations with appropriate permissions rather than running the entire application as root.

## Development Workflow

1. Developed the application in Visual Studio Code on Windows.
2. Organized the application into modular Python files.
3. Managed project dependencies through `requirements.txt`.
4. Used Git for version control and GitHub for source-code hosting.
5. Accessed the project directory through Ubuntu on WSL 2.
6. Created a separate Linux virtual environment.
7. Installed dependencies and executed the application in Ubuntu.
8. Tested selected Linux system administration and monitoring features.

## Future Enhancements

- Add a graphical dashboard for system monitoring.
- Implement automated email notifications for resource alerts.
- Add scheduled system health reports.
- Improve test coverage across all modules.
- Add historical resource utilization tracking.

## Author

**Pratik Choudhary**  
MCA (AI/ML)  
Student ID: 2601940005

## Repository

[GitHub – Linux-Based Administration Toolkit](https://github.com/pratik9153/LINUX-CAPSTONE-PROJECT)

---

*Developed as an MCA capstone project to explore Python-based Linux system administration, automation, and monitoring.*
