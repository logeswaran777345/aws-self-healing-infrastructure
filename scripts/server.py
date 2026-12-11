
import json
import os
import psutil
from pathlib import Path
from http.server import HTTPServer, BaseHTTPRequestHandler

PROJECT_DIR = Path(__file__).resolve().parents[1]
DASHBOARD_FILE = PROJECT_DIR / "dashboard" / "index.html"
LOG_FILE = PROJECT_DIR / "screenshots" / "recovery_log.json"


class MonitorServer(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/api/events":

            if LOG_FILE.exists():
                events = [
                    json.loads(line)
                    for line in LOG_FILE.read_text(
                        encoding="utf-8"
                    ).splitlines()
                    if line.strip()
                ]
            else:
                events = []

            response = json.dumps(events).encode()

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(response)

        elif self.path == "/api/metrics":

            data = {
                "cpu": psutil.cpu_percent(interval=0.5),
                "ram": psutil.virtual_memory().percent,
                "disk": psutil.disk_usage(
                    os.path.abspath(os.sep)
                ).percent,
                "status": "HEALTHY"
            }

            if data["cpu"] > 80 or data["ram"] > 80:
                data["status"] = "WARNING"

            response = json.dumps(data).encode()

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(response)

        elif self.path == "/":

            response = DASHBOARD_FILE.read_bytes()

            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(response)

        else:
            self.send_error(404)


print("Monitoring server starting...")
print("Dashboard: http://localhost:8000")
print("Metrics API: http://localhost:8000/api/metrics")
print("Recovery API: http://localhost:8000/api/events")

HTTPServer(("0.0.0.0", 8000), MonitorServer).serve_forever()