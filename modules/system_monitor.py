
import psutil
import platform
from datetime import datetime


def get_system_information():

    print("\n========== SYSTEM INFORMATION ==========")

    print("Operating System:", platform.system())
    print("OS Version:", platform.release())
    print("Architecture:", platform.machine())
    print("Processor:", platform.processor())

    print("System Boot Time:",
          datetime.fromtimestamp(psutil.boot_time()))

    print("========================================")


def get_cpu_information():

    print("\n========== CPU MONITORING ==========")

    cpu_usage = psutil.cpu_percent(interval=1)

    print("CPU Usage:", cpu_usage, "%")
    print("CPU Cores:", psutil.cpu_count(logical=False))
    print("Logical Cores:", psutil.cpu_count(logical=True))

    if cpu_usage > 80:
        print("WARNING: High CPU Usage!")
    else:
        print("CPU Status: NORMAL")

    print("===================================")


def get_memory_information():

    print("\n========== MEMORY MONITORING ==========")

    memory = psutil.virtual_memory()
    swap = psutil.swap_memory()

    print("Total RAM:",
          round(memory.total / (1024 ** 3), 2), "GB")

    print("Used RAM:",
          round(memory.used / (1024 ** 3), 2), "GB")

    print("Available RAM:",
          round(memory.available / (1024 ** 3), 2), "GB")

    print("RAM Usage:", memory.percent, "%")

    print("Swap Usage:", swap.percent, "%")

    if memory.percent > 85:
        print("WARNING: High Memory Usage!")
    else:
        print("Memory Status: NORMAL")

    print("=======================================")
