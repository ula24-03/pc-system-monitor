"""Collect a single point-in-time snapshot for the dashboard and API."""

from pathlib import Path
import platform

import psutil


def collect_stats():
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage(Path.home().anchor)

    return {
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
    }
