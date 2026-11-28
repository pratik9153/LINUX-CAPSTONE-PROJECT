
import psutil
import json
import time
from pathlib import Path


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
        print("Configuration unavailable. Using default settings.")
        return default_config


def check_resource_alerts():

    config = load_config()

    print("\n========== RESOURCE ALERTS ==========")

    # CPU Monitoring
    cpu_usage = psutil.cpu_percent(interval=1)

    print("\nCPU Usage:", cpu_usage, "%")

    if cpu_usage > config["cpu_threshold"]:
        print("WARNING: High CPU Usage!")
    else:
        print("CPU Status: NORMAL")

    # Memory Monitoring
    memory = psutil.virtual_memory()

    print("\nRAM Usage:", memory.percent, "%")

    if memory.percent > config["memory_threshold"]:
        print("WARNING: High Memory Usage!")
    else:
        print("Memory Status: NORMAL")

    # Disk Monitoring
    disk_path = Path(__file__).resolve().anchor or "/"

    disk = psutil.disk_usage(disk_path)

    print("\nDisk Usage:", disk.percent, "%")

    if disk.percent > config["disk_threshold"]:
        print("WARNING: High Disk Usage!")
    else:
        print("Disk Status: NORMAL")

    print("\n=====================================")


def continuous_monitoring():

    config = load_config()

    interval = max(1, int(config["monitor_interval"]))

    print("\nStarting Continuous Monitoring...")
    print("Monitoring Interval:", interval, "seconds")
    print("Press CTRL+C to stop.")

    try:

        while True:

            check_resource_alerts()

            print(f"\nNext monitoring cycle in {interval} seconds...")

            time.sleep(interval)

    except KeyboardInterrupt:

        print("\nContinuous Monitoring Stopped.")
