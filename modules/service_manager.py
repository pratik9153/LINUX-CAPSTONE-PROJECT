
import subprocess
import platform
import re


def is_linux():

    return platform.system() == "Linux"


def validate_service_name(service_name):

    return bool(
        re.fullmatch(r"[A-Za-z0-9_.@:-]+", service_name)
    )


def execute_systemctl(action, service_name=None):

    if not is_linux():
        print("This feature is available only on Linux.")
        return

    allowed_actions = [
        "status",
        "start",
        "stop",
        "restart",
        "enable"
    ]

    if action not in allowed_actions:
        print("Invalid service operation.")
        return

    command = ["systemctl", action]

    if service_name:
        if not validate_service_name(service_name):
            print("Invalid service name.")
            return

        command.append(service_name)

    try:

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=15
        )

        if result.stdout:
            print(result.stdout)

        if result.stderr:
            print(result.stderr)

        if result.returncode != 0:
            print("Service operation failed.")

    except FileNotFoundError:
        print("systemctl command not found.")

    except subprocess.TimeoutExpired:
        print("Service operation timed out.")


def check_service_status():

    print("\n========== SERVICE STATUS ==========")

    service_name = input("Enter service name: ").strip()

    execute_systemctl("status", service_name)

    print("====================================")


def start_service():

    print("\n========== START SERVICE ==========")

    service_name = input("Enter service name: ").strip()

    confirmation = input(
        f"Confirm starting {service_name}? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        execute_systemctl("start", service_name)
    else:
        print("Operation cancelled.")

    print("==================================")


def stop_service():

    print("\n========== STOP SERVICE ==========")

    service_name = input("Enter service name: ").strip()

    confirmation = input(
        f"WARNING: Stop {service_name}? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        execute_systemctl("stop", service_name)
    else:
        print("Operation cancelled.")

    print("==================================")


def restart_service():

    print("\n========== RESTART SERVICE ==========")

    service_name = input("Enter service name: ").strip()

    confirmation = input(
        f"Confirm restarting {service_name}? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        execute_systemctl("restart", service_name)
    else:
        print("Operation cancelled.")

    print("====================================")


def enable_service():

    print("\n========== ENABLE SERVICE ==========")

    service_name = input("Enter service name: ").strip()

    confirmation = input(
        f"Enable {service_name} at startup? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        execute_systemctl("enable", service_name)
    else:
        print("Operation cancelled.")

    print("====================================")


def list_active_services():

    print("\n========== ACTIVE SERVICES ==========")

    if not is_linux():
        print("This feature is available only on Linux.")
        return

    try:

        result = subprocess.run(
            [
                "systemctl",
                "list-units",
                "--type=service",
                "--state=running",
                "--no-pager"
            ],
            capture_output=True,
            text=True,
            timeout=20
        )

        print(result.stdout)

        if result.returncode != 0:
            print("Unable to retrieve active services.")
            print(result.stderr)

    except FileNotFoundError:
        print("systemctl command not found.")

    except subprocess.TimeoutExpired:
        print("Service listing timed out.")

    print("====================================")
