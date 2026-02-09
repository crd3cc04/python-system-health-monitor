import psutil
import time
import argparse

# ===== Color Codes =====
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

def colorize(value, threshold):
    if value < threshold * 0.8:
        return f"{GREEN}{value}%{RESET}"
    elif value < threshold:
        return f"{YELLOW}{value}%{RESET}"
    else:
        return f"{RED}{value}%{RESET}"

def get_system_health(args):
    print("\n===== System Health Report =====")

    # CPU usage
    cpu = psutil.cpu_percent(interval=1)
    cpu_display = colorize(cpu, args.cpu_threshold)
    print(f"CPU Usage: {cpu_display}")

    # Memory usage
    memory = psutil.virtual_memory().percent
    memory_display = colorize(memory, args.memory_threshold)
    print(f"Memory Usage: {memory_display}")

    # Disk usage
    disk = psutil.disk_usage('/').percent
    disk_display = colorize(disk, args.disk_threshold)
    print(f"Disk Usage: {disk_display}")

    # Running processes
    processes = len(psutil.pids())
    print(f"Running Processes: {processes}")

    # System uptime
    uptime_seconds = time.time() - psutil.boot_time()
    uptime_hours = uptime_seconds / 3600
    print(f"System Uptime: {uptime_hours:.2f} hours")

    # Alerts
    print("\n===== Alerts =====")
    alerts = []

    if cpu > args.cpu_threshold:
        alerts.append(f"⚠️ CPU usage above threshold ({cpu}% > {args.cpu_threshold}%)")
    if memory > args.memory_threshold:
        alerts.append(f"⚠️ Memory usage above threshold ({memory}% > {args.memory_threshold}%)")
    if disk > args.disk_threshold:
        alerts.append(f"⚠️ Disk usage above threshold ({disk}% > {args.disk_threshold}%)")

    if alerts:
        for alert in alerts:
            print(f"{RED}{alert}{RESET}")
    else:
        print(f"{GREEN}No alerts. System is healthy.{RESET}")

def parse_args():
    parser = argparse.ArgumentParser(description="System Health Monitor CLI")

    parser.add_argument("--cpu-threshold", type=int, default=80,
                        help="CPU usage alert threshold (default: 80)")
    parser.add_argument("--memory-threshold", type=int, default=80,
                        help="Memory usage alert threshold (default: 80)")
    parser.add_argument("--disk-threshold", type=int, default=85,
                        help="Disk usage alert threshold (default: 85)")

    return parser.parse_args()

if __name__ == "__main__":
    args = parse_args()
    get_system_health(args)
