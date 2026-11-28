
import psutil
import platform


# ==========================================
# HELPER FUNCTION: CONVERT BYTES TO GB
# ==========================================

def convert_to_gb(size):

    return round(size / (1024 ** 3), 2)


# ==========================================
# HELPER FUNCTION: DISPLAY DISK STATUS
# ==========================================

def display_disk_status(usage):

    if usage.percent >= 90:
        print("WARNING: CRITICAL DISK USAGE!")

    elif usage.percent >= 80:
        print("WARNING: HIGH DISK USAGE!")

    else:
        print("Disk Status: NORMAL")


# ==========================================
# DISK MONITORING
# ==========================================

def get_disk_information():

    print("\n========== DISK MONITORING ==========")

    # Select root partition according to OS
    if platform.system() == "Windows":
        path = "C:\\"
    else:
        path = "/"

    try:

        disk = psutil.disk_usage(path)

        print("\nDisk Path:", path)

        print("Total Space:",
              convert_to_gb(disk.total), "GB")

        print("Used Space:",
              convert_to_gb(disk.used), "GB")

        print("Free Space:",
              convert_to_gb(disk.free), "GB")

        print("Disk Usage:", disk.percent, "%")

        print("\nDisk Health Status:")
        display_disk_status(disk)

    except (PermissionError, OSError) as error:

        print("Unable to retrieve disk information:", error)

    print("\n=====================================")


# ==========================================
# PARTITION INFORMATION
# ==========================================

def get_partition_information():

    print("\n========== PARTITION INFORMATION ==========")

    try:

        partitions = psutil.disk_partitions(
            all=False
        )

        if not partitions:
            print("No partitions found.")
            return

        for index, partition in enumerate(partitions, start=1):

            print(f"\n---------- PARTITION {index} ----------")

            print("Device:", partition.device)

            print("Mount Point:", partition.mountpoint)

            print("File System:", partition.fstype)

            try:

                usage = psutil.disk_usage(
                    partition.mountpoint
                )

                print("Total Space:",
                      convert_to_gb(usage.total), "GB")

                print("Used Space:",
                      convert_to_gb(usage.used), "GB")

                print("Free Space:",
                      convert_to_gb(usage.free), "GB")

                print("Usage:", usage.percent, "%")

                display_disk_status(usage)

            except (PermissionError, OSError) as error:

                print("Unable to access partition:", error)

    except (PermissionError, OSError) as error:

        print("Unable to retrieve partition information:", error)

    print("\n===========================================")


# ==========================================
# DISK USAGE SUMMARY
# ==========================================

def get_disk_summary():

    print("\n========== DISK USAGE SUMMARY ==========")

    try:

        partitions = psutil.disk_partitions(all=False)

        total_space = 0
        used_space = 0
        free_space = 0

        for partition in partitions:

            try:

                usage = psutil.disk_usage(
                    partition.mountpoint
                )

                total_space += usage.total
                used_space += usage.used
                free_space += usage.free

            except (PermissionError, OSError):
                continue

        if total_space == 0:
            print("No accessible disk partitions found.")
            return

        print("Total Space:",
              convert_to_gb(total_space), "GB")

        print("Used Space:",
              convert_to_gb(used_space), "GB")

        print("Free Space:",
              convert_to_gb(free_space), "GB")

        print("Overall Usage:",
              round((used_space / total_space) * 100, 2), "%")

    except (PermissionError, OSError) as error:

        print("Unable to generate disk summary:", error)

    print("========================================")
