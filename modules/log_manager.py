
import subprocess
import platform
from pathlib import Path
from datetime import datetime


def get_system_logs():

    print("\n========== RECENT SYSTEM LOGS ==========")

    if platform.system() != "Linux":
        print("System log monitoring is available only on Linux.")
        return

    try:

        result = subprocess.run(
            ["journalctl", "-n", "50", "--no-pager"],
            capture_output=True,
            text=True,
            timeout=20
        )

        if result.returncode == 0:
            print(result.stdout)
        else:
            print("Unable to retrieve system logs.")
            print(result.stderr)

    except FileNotFoundError:
        print("journalctl command not found.")

    except subprocess.TimeoutExpired:
        print("Log retrieval timed out.")

    print("========================================")


def get_error_logs():

    print("\n========== SYSTEM ERROR LOGS ==========")

    if platform.system() != "Linux":
        print("This feature is available only on Linux.")
        return

    try:

        result = subprocess.run(
            [
                "journalctl",
                "-p", "err",
                "-n", "30",
                "--no-pager"
            ],
            capture_output=True,
            text=True,
            timeout=20
        )

        if result.returncode == 0:
            print(result.stdout)
        else:
            print("Unable to retrieve error logs.")
            print(result.stderr)

    except FileNotFoundError:
        print("journalctl command not found.")

    except subprocess.TimeoutExpired:
        print("Log retrieval timed out.")

    print("=======================================")


def get_warning_logs():

    print("\n========== SYSTEM WARNING LOGS ==========")

    if platform.system() != "Linux":
        print("This feature is available only on Linux.")
        return

    try:

        result = subprocess.run(
            [
                "journalctl",
                "-p", "warning",
                "-n", "30",
                "--no-pager"
            ],
            capture_output=True,
            text=True,
            timeout=20
        )

        if result.returncode == 0:
            print(result.stdout)
        else:
            print("Unable to retrieve warning logs.")
            print(result.stderr)

    except FileNotFoundError:
        print("journalctl command not found.")

    except subprocess.TimeoutExpired:
        print("Log retrieval timed out.")

    print("=========================================")


def search_logs():

    print("\n========== SEARCH SYSTEM LOGS ==========")

    keyword = input("Enter keyword to search: ").strip()

    if not keyword:
        print("Keyword cannot be empty.")
        return

    if platform.system() != "Linux":
        print("This feature is available only on Linux.")
        return

    try:

        result = subprocess.run(
            ["journalctl", "-n", "500", "--no-pager"],
            capture_output=True,
            text=True,
            timeout=20
        )

        if result.returncode != 0:
            print("Unable to retrieve logs.")
            print(result.stderr)
            return

        matches = [
            line for line in result.stdout.splitlines()
            if keyword.lower() in line.lower()
        ]

        if matches:
            for line in matches:
                print(line)
        else:
            print("No matching logs found.")

    except FileNotFoundError:
        print("journalctl command not found.")

    except subprocess.TimeoutExpired:
        print("Log search timed out.")

    print("========================================")


def save_system_logs():

    print("\n========== SAVE SYSTEM LOGS ==========")

    if platform.system() != "Linux":
        print("This feature is available only on Linux.")
        return

    try:

        result = subprocess.run(
            ["journalctl", "-n", "100", "--no-pager"],
            capture_output=True,
            text=True,
            timeout=20
        )

        if result.returncode != 0:
            print("Unable to retrieve system logs.")
            print(result.stderr)
            return

        log_directory = Path(__file__).resolve().parent.parent / "logs"

        log_directory.mkdir(parents=True, exist_ok=True)

        filename = datetime.now().strftime(
            "system_logs_%Y%m%d_%H%M%S.log"
        )

        log_file = log_directory / filename

        log_file.write_text(
            result.stdout,
            encoding="utf-8"
        )

        print("Logs saved successfully!")
        print("File:", log_file)

    except FileNotFoundError:
        print("journalctl command not found.")

    except subprocess.TimeoutExpired:
        print("Log retrieval timed out.")

    except OSError as error:
        print("Unable to save logs:", error)

    print("======================================")
