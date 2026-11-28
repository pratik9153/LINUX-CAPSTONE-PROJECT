
import psutil


def get_running_processes():

    print("\n========== RUNNING PROCESSES ==========")

    print(f"{'PID':<10} {'PROCESS NAME':<30} {'CPU %':<10} {'MEMORY %':<10}")

    for process in psutil.process_iter(
        ['pid', 'name', 'cpu_percent', 'memory_percent']
    ):

        try:
            info = process.info

            print(
                f"{info['pid']:<10} "
                f"{(info['name'] or 'Unknown')[:29]:<30} "
                f"{info['cpu_percent']:<10.2f} "
                f"{info['memory_percent']:<10.2f}"
            )

        except (psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess):
            continue

    print("=======================================")


def search_process():

    print("\n========== SEARCH PROCESS ==========")

    process_name = input("Enter process name: ").strip().lower()

    if not process_name:
        print("Process name cannot be empty.")
        return

    found = False

    for process in psutil.process_iter(['pid', 'name']):

        try:
            name = process.info['name'] or ""

            if process_name in name.lower():

                print("PID:", process.info['pid'])
                print("Process Name:", name)

                found = True

        except (psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess):
            continue

    if not found:
        print("Process not found.")

    print("====================================")


def terminate_process():

    print("\n========== TERMINATE PROCESS ==========")

    try:
        pid = int(input("Enter process PID: "))

        process = psutil.Process(pid)

        print("Process Name:", process.name())
        print("Process PID:", process.pid)

        confirmation = input(
            "Are you sure you want to terminate this process? (yes/no): "
        ).strip().lower()

        if confirmation == "yes":

            process.terminate()

            try:
                process.wait(timeout=3)
                print("Process terminated successfully.")

            except psutil.TimeoutExpired:
                print("Process did not exit in time. No force kill performed.")

        else:
            print("Termination cancelled.")

    except ValueError:
        print("Invalid PID. Enter a numeric process ID.")

    except psutil.NoSuchProcess:
        print("Process does not exist.")

    except psutil.AccessDenied:
        print("Permission denied. Cannot terminate this process.")

    print("=======================================")
