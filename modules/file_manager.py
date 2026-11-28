
from pathlib import Path
from datetime import datetime


def get_directory():

    directory = input("Enter directory path: ").strip()

    if not directory:
        print("Directory path cannot be empty.")
        return None

    path = Path(directory).expanduser()

    if not path.exists():
        print("Directory does not exist.")
        return None

    if not path.is_dir():
        print("The specified path is not a directory.")
        return None

    return path


def list_files():

    print("\n========== LIST FILES ==========")

    directory = get_directory()

    if directory is None:
        return

    try:

        for item in sorted(directory.iterdir()):

            if item.is_dir():
                print("[DIR] ", item.name)

            else:
                print("[FILE]", item.name)

    except PermissionError:
        print("Permission denied.")

    print("================================")


def create_directory():

    print("\n========== CREATE DIRECTORY ==========")

    parent = get_directory()

    if parent is None:
        return

    name = input("Enter new directory name: ").strip()

    if not name or name in (".", "..") or "/" in name or "\\" in name:
        print("Invalid directory name.")
        return

    new_directory = parent / name

    try:

        new_directory.mkdir(exist_ok=False)

        print("Directory created successfully!")
        print("Path:", new_directory)

    except FileExistsError:
        print("Directory already exists.")

    except PermissionError:
        print("Permission denied.")

    print("======================================")


def create_file():

    print("\n========== CREATE FILE ==========")

    parent = get_directory()

    if parent is None:
        return

    name = input("Enter file name: ").strip()

    if (
        not name
        or name in (".", "..")
        or "/" in name
        or "\\" in name
    ):
        print("Invalid file name.")
        return

    new_file = parent / name

    try:

        with new_file.open("x", encoding="utf-8"):
            pass

        print("File created successfully!")
        print("Path:", new_file)

    except FileExistsError:
        print("File already exists.")

    except PermissionError:
        print("Permission denied.")

    print("================================")


def get_file_information():

    print("\n========== FILE INFORMATION ==========")

    file_path = input("Enter file path: ").strip()

    if not file_path:
        print("File path cannot be empty.")
        return

    path = Path(file_path).expanduser()

    try:

        if not path.exists() or not path.is_file():
            print("File not found.")
            return

        info = path.stat()

        print("File Name:", path.name)

        print("File Size:",
              round(info.st_size / 1024, 2), "KB")

        print("Created/Changed:",
              datetime.fromtimestamp(info.st_ctime))

        print("Last Modified:",
              datetime.fromtimestamp(info.st_mtime))

    except PermissionError:
        print("Permission denied.")

    print("======================================")


def delete_file():

    print("\n========== DELETE FILE ==========")

    file_path = input("Enter file path: ").strip()

    if not file_path:
        print("File path cannot be empty.")
        return

    path = Path(file_path).expanduser()

    try:

        if not path.exists() or not path.is_file():
            print("File not found.")
            return

        confirmation = input(
            f"Are you sure you want to delete {path.name}? (yes/no): "
        ).strip().lower()

        if confirmation == "yes":

            path.unlink()

            print("File deleted successfully!")

        else:
            print("Deletion cancelled.")

    except PermissionError:
        print("Permission denied.")

    print("================================")


def delete_directory():

    print("\n========== DELETE DIRECTORY ==========")

    directory_path = input("Enter directory path: ").strip()

    if not directory_path:
        print("Directory path cannot be empty.")
        return

    path = Path(directory_path).expanduser()

    try:

        if not path.exists() or not path.is_dir():
            print("Directory not found.")
            return

        confirmation = input(
            f"Delete empty directory {path}? (yes/no): "
        ).strip().lower()

        if confirmation == "yes":

            path.rmdir()

            print("Empty directory deleted successfully!")

        else:
            print("Deletion cancelled.")

    except OSError as error:
        print("Unable to delete directory:", error)

    print("======================================")


def search_files():

    print("\n========== SEARCH FILES ==========")

    directory = get_directory()

    if directory is None:
        return

    keyword = input("Enter file name or keyword: ").strip()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    try:

        matches = [
            item for item in directory.iterdir()
            if keyword.lower() in item.name.lower()
        ]

        if matches:

            print("\nSearch Results:")

            for item in matches:
                print(item.name)

        else:
            print("No matching files found.")

    except PermissionError:
        print("Permission denied.")

    print("==================================")
