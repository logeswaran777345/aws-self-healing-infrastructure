
import psutil
import time
from datetime import datetime

def monitor_server():
    print("\n===== SERVER HEALTH MONITOR =====")

    while True:
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent
        disk = psutil.disk_usage('/').percent

        print("\nTime:", datetime.now().strftime("%H:%M:%S"))
        print("CPU Usage:", cpu, "%")
        print("RAM Usage:", ram, "%")
        print("Disk Usage:", disk, "%")

        if cpu > 80 or ram > 80:
            print("STATUS: WARNING - High Resource Usage")
        else:
            print("STATUS: HEALTHY")

        print("-------------------------------")
        time.sleep(3)

if __name__ == "__main__":
    monitor_server()
