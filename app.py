from flask import Flask, jsonify, render_template
import psutil
import platform
from pathlib import Path

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/stats")
def stats():
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage(Path.home().anchor)

    return jsonify({
        "cpu": psutil.cpu_percent(interval=0.1),
        "cores": psutil.cpu_count(logical=True),
        "ram": ram.percent,
        "ram_total": round(ram.total / 1024**3, 2),
        "ram_used": round(ram.used / 1024**3, 2),
        "disk": disk.percent,
        "disk_total": round(disk.total / 1024**3, 2),
        "disk_free": round(disk.free / 1024**3, 2),
        "os": platform.system(),
        "architecture": platform.machine(),
        "python": platform.python_version()
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=False)
