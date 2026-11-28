
import socket
import psutil
import platform
import subprocess


def get_network_information():

    print("\n========== NETWORK INFORMATION ==========")

    hostname = socket.gethostname()

    print("Hostname:", hostname)

    try:
        local_ip = socket.gethostbyname(hostname)
        print("Local IP Address:", local_ip)

    except socket.gaierror:
        print("Unable to retrieve local IP.")

    print("\nNetwork Interfaces:")

    interfaces = psutil.net_if_addrs()

    for interface, addresses in interfaces.items():

        print("\nInterface:", interface)

        for address in addresses:

            if address.family == socket.AF_INET:
                print("IPv4 Address:", address.address)

            elif address.family == socket.AF_INET6:
                print("IPv6 Address:", address.address)

    print("=========================================")


def check_internet_connectivity():

    print("\n========== INTERNET CONNECTIVITY ==========")

    try:
        connection = socket.create_connection(
            ("8.8.8.8", 53),
            timeout=3
        )

        connection.close()

        print("Internet Status: CONNECTED")

    except OSError:
        print("Internet Status: NOT CONNECTED")

    print("============================================")


def check_host_reachability():

    print("\n========== HOST REACHABILITY ==========")

    host = input("Enter hostname or IP address: ").strip()

    if not host:
        print("Hostname cannot be empty.")
        return

    if any(char.isspace() for char in host):
        print("Invalid hostname.")
        return

    command = ["ping"]

    if platform.system() == "Windows":
        command.extend(["-n", "4"])
    else:
        command.extend(["-c", "4"])

    command.append(host)

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=15
        )

        if result.returncode == 0:
            print("Host is reachable.")
        else:
            print("Host is not reachable.")

    except subprocess.TimeoutExpired:
        print("Ping operation timed out.")

    except FileNotFoundError:
        print("Ping command is not available.")

    print("=======================================")


def get_network_statistics():

    print("\n========== NETWORK STATISTICS ==========")

    stats = psutil.net_io_counters()

    print("Bytes Sent:",
          round(stats.bytes_sent / (1024 ** 2), 2), "MB")

    print("Bytes Received:",
          round(stats.bytes_recv / (1024 ** 2), 2), "MB")

    print("Packets Sent:", stats.packets_sent)

    print("Packets Received:", stats.packets_recv)

    print("========================================")
