
from modules.system_monitor import (
    get_system_information,
    get_cpu_information,
    get_memory_information
)

from modules.disk_manager import (
    get_disk_information,
    get_partition_information,
    get_disk_summary
)

from modules.process_manager import (
    get_running_processes,
    search_process,
    terminate_process
)

from modules.network_monitor import (
    get_network_information,
    check_internet_connectivity,
    check_host_reachability,
    get_network_statistics
)

from modules.service_manager import (
    check_service_status,
    start_service,
    stop_service,
    restart_service,
    enable_service,
    list_active_services
)

from modules.log_manager import (
    get_system_logs,
    get_error_logs,
    get_warning_logs,
    search_logs,
    save_system_logs
)

from modules.file_manager import (
    list_files,
    create_directory,
    create_file,
    get_file_information,
    delete_file,
    delete_directory,
    search_files
)

from utils.alerts import (
    check_resource_alerts,
    continuous_monitoring
)

from utils.report_generator import (
    generate_system_report
)


# ==========================================
# APPLICATION HEADER
# ==========================================

def display_header():

    print("\n")
    print("=" * 55)
    print("              LINUX ADMIN TOOLKIT")
    print("       SYSTEM ADMINISTRATION & MONITORING")
    print("=" * 55)


# ==========================================
# PROCESS MANAGEMENT MENU
# ==========================================

def process_menu():

    while True:

        print("\n========== PROCESS MANAGEMENT ==========")

        print("1. Display Running Processes")
        print("2. Search Process")
        print("3. Terminate Process")
        print("4. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            get_running_processes()

        elif choice == "2":
            search_process()

        elif choice == "3":
            terminate_process()

        elif choice == "4":
            break

        else:
            print("Invalid choice! Try again.")


# ==========================================
# SERVICE MANAGEMENT MENU
# ==========================================

def service_menu():

    while True:

        print("\n========== SERVICE MANAGEMENT ==========")

        print("1. Check Service Status")
        print("2. Start Service")
        print("3. Stop Service")
        print("4. Restart Service")
        print("5. Enable Service")
        print("6. List Active Services")
        print("7. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            check_service_status()

        elif choice == "2":
            start_service()

        elif choice == "3":
            stop_service()

        elif choice == "4":
            restart_service()

        elif choice == "5":
            enable_service()

        elif choice == "6":
            list_active_services()

        elif choice == "7":
            break

        else:
            print("Invalid choice! Try again.")


# ==========================================
# LOG MANAGEMENT MENU
# ==========================================

def log_menu():

    while True:

        print("\n========== LOG MANAGEMENT ==========")

        print("1. View Recent System Logs")
        print("2. View Error Logs")
        print("3. View Warning Logs")
        print("4. Search System Logs")
        print("5. Save System Logs")
        print("6. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            get_system_logs()

        elif choice == "2":
            get_error_logs()

        elif choice == "3":
            get_warning_logs()

        elif choice == "4":
            search_logs()

        elif choice == "5":
            save_system_logs()

        elif choice == "6":
            break

        else:
            print("Invalid choice! Try again.")


# ==========================================
# FILE MANAGEMENT MENU
# ==========================================

def file_menu():

    while True:

        print("\n========== FILE MANAGEMENT ==========")

        print("1. List Files and Directories")
        print("2. Create Directory")
        print("3. Create File")
        print("4. View File Information")
        print("5. Delete File")
        print("6. Delete Empty Directory")
        print("7. Search Files")
        print("8. Back to Main Menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            list_files()

        elif choice == "2":
            create_directory()

        elif choice == "3":
            create_file()

        elif choice == "4":
            get_file_information()

        elif choice == "5":
            delete_file()

        elif choice == "6":
            delete_directory()

        elif choice == "7":
            search_files()

        elif choice == "8":
            break

        else:
            print("Invalid choice! Try again.")


# ==========================================
# MAIN APPLICATION MENU
# ==========================================

def main():

    while True:

        display_header()

        print("\n--- SYSTEM MONITORING ---")

        print("1. System Information")
        print("2. CPU Monitoring")
        print("3. Memory Monitoring")
        print("4. Disk Monitoring")
        print("5. Partition Information")
        print("6. Disk Usage Summary")

        print("\n--- PROCESS & NETWORK MANAGEMENT ---")

        print("7. Process Management")
        print("8. Network Information")
        print("9. Internet Connectivity")
        print("10. Host Reachability")
        print("11. Network Statistics")

        print("\n--- SYSTEM ADMINISTRATION ---")

        print("12. Service Management")
        print("13. Log Management")
        print("14. File Management")

        print("\n--- AUTOMATION & REPORTING ---")

        print("15. Check Resource Alerts")
        print("16. Continuous Monitoring")
        print("17. Generate System Health Report")

        print("\n18. Exit")

        print("\n" + "=" * 55)

        choice = input("\nEnter your choice: ").strip()

        try:

            # SYSTEM MONITORING

            if choice == "1":
                get_system_information()

            elif choice == "2":
                get_cpu_information()

            elif choice == "3":
                get_memory_information()

            elif choice == "4":
                get_disk_information()

            elif choice == "5":
                get_partition_information()

            elif choice == "6":
                get_disk_summary()

            # PROCESS MANAGEMENT

            elif choice == "7":
                process_menu()

            # NETWORK MANAGEMENT

            elif choice == "8":
                get_network_information()

            elif choice == "9":
                check_internet_connectivity()

            elif choice == "10":
                check_host_reachability()

            elif choice == "11":
                get_network_statistics()

            # SYSTEM ADMINISTRATION

            elif choice == "12":
                service_menu()

            elif choice == "13":
                log_menu()

            elif choice == "14":
                file_menu()

            # AUTOMATION

            elif choice == "15":
                check_resource_alerts()

            elif choice == "16":
                continuous_monitoring()

            # REPORT GENERATION

            elif choice == "17":
                generate_system_report()

            # EXIT

            elif choice == "18":

                print("\nThank you for using Linux Admin Toolkit!")
                print("Application closed successfully.")

                break

            else:

                print("\nInvalid choice! Please select 1-18.")

        except KeyboardInterrupt:

            print("\nCurrent operation interrupted by user.")

        except Exception as error:

            print("\nAn unexpected error occurred:")
            print(error)


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\nLinux Admin Toolkit closed by user.")
