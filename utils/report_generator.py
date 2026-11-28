
import psutil
import platform
import json

from pathlib import Path
from datetime import datetime


# Configuration file path
CONFIG_PATH = (
    Path(__file__).resolve().parent.parent
    / "config"
    / "config.json"
)


def load_config():

    default_config = {
        "cpu_threshold": 80,
        "memory_threshold": 85,
        "disk_threshold": 80,
        "monitor_interval": 5
    }

    try:

        with open(CONFIG_PATH, "r", encoding="utf-8") as file:
            config = json.load(file)

        return {**default_config, **config}

    except (FileNotFoundError, json.JSONDecodeError):
        print("Configuration unavailable. Using default thresholds.")
        return default_config


def generate_system_report():

    print("\n========== GENERATING SYSTEM REPORT ==========")

    # Load configuration
    config = load_config()

    # System Information
    os_name = platform.system()
    os_version = platform.release()
    hostname = platform.node()

    # CPU Information
    cpu_usage = psutil.cpu_percent(interval=1)

    # Memory Information
    memory = psutil.virtual_memory()

    # Disk Information
    disk_path = Path(__file__).resolve().anchor or "/"
    disk = psutil.disk_usage(disk_path)

    # System Uptime
    uptime_seconds = (
        datetime.now().timestamp() - psutil.boot_time()
    )

    uptime_hours = round(uptime_seconds / 3600, 2)

    # Health Status using configured thresholds
    if (
        cpu_usage > config["cpu_threshold"]
        or memory.percent > config["memory_threshold"]
        or disk.percent > config["disk_threshold"]
    ):

        health_status = "WARNING"

    else:

        health_status = "HEALTHY"

    # Generate report content
    report = f"""
==================================================
              LINUX ADMIN TOOLKIT
               SYSTEM HEALTH REPORT
==================================================

REPORT INFORMATION
--------------------------------------------------
Generated At       : {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

SYSTEM INFORMATION
--------------------------------------------------
Operating System   : {os_name}
OS Version         : {os_version}
Hostname           : {hostname}

CPU INFORMATION
--------------------------------------------------
CPU Usage          : {cpu_usage}%
CPU Threshold      : {config["cpu_threshold"]}%

MEMORY INFORMATION
--------------------------------------------------
Total RAM          : {round(memory.total / (1024**3), 2)} GB
Used RAM           : {round(memory.used / (1024**3), 2)} GB
Available RAM      : {round(memory.available / (1024**3), 2)} GB
Memory Usage       : {memory.percent}%
Memory Threshold  : {config["memory_threshold"]}%

DISK INFORMATION
--------------------------------------------------
Disk Path          : {disk_path}
Total Disk         : {round(disk.total / (1024**3), 2)} GB
Used Disk          : {round(disk.used / (1024**3), 2)} GB
Free Disk          : {round(disk.free / (1024**3), 2)} GB
Disk Usage         : {disk.percent}%
Disk Threshold     : {config["disk_threshold"]}%

SYSTEM UPTIME
--------------------------------------------------
Uptime             : {uptime_hours} Hours

OVERALL SYSTEM HEALTH
--------------------------------------------------
Health Status      : {health_status}

==================================================
                 END OF REPORT
==================================================
"""

    # Create reports directory
    report_directory = (
        Path(__file__).resolve().parent.parent / "reports"
    )

    report_directory.mkdir(parents=True, exist_ok=True)

    # Generate unique report filename
    filename = datetime.now().strftime(
        "system_report_%Y%m%d_%H%M%S.txt"
    )

    report_path = report_directory / filename

    # Save report
    report_path.write_text(
        report,
        encoding="utf-8"
    )

    print(report)

    print("Report generated successfully!")
    print("Saved Location:", report_path)

    print("==================================================")
