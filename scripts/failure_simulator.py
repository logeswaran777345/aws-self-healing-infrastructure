
import time
import json
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parents[1] / "screenshots" / "recovery_log.json"

def save_event(status, message):
    LOG_FILE.parent.mkdir(exist_ok=True)

    event = {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": status,
        "message": message
    }

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(event) + "\n")

def simulate_failure():
    print("Starting server health simulation...")

    save_event("HEALTHY", "Server is running normally")
    print("SERVER STATUS: HEALTHY")

    time.sleep(3)

    print("\nSimulating server failure...")
    save_event("FAILED", "Simulated server failure detected")
    print("SERVER STATUS: FAILED")

    time.sleep(3)

    print("\nStarting recovery process...")
    save_event("RECOVERING", "Recovery process started")
    print("RECOVERY: IN PROGRESS")

    time.sleep(3)

    save_event("RECOVERED", "Simulated recovery completed")
    print("SERVER STATUS: RECOVERED")

if __name__ == "__main__":
    simulate_failure()
