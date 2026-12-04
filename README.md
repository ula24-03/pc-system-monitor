# PC System Monitor

A lightweight real-time system monitoring dashboard built with Python, Flask and psutil.

## Features

- Real-time CPU monitoring
- RAM and disk usage
- CPU performance history
- System information
- Responsive dark dashboard
- REST API

## Installation

```bash
python -m venv .venv
pip install -r requirements.txt
python app.py
```

Activate the virtual environment before installing dependencies.

Open http://127.0.0.1:5050

## API

GET /api/stats

## Technologies

Python, Flask, psutil, HTML, CSS and JavaScript.

## Version

1.0.0

## Sampling and verification

Use **Pause sampling** to inspect the last 60 CPU readings. Resume continues the same graph. Each request finishes before the next interval begins, including after a temporary connection failure. RAM and disk sizes are in GiB. The API returns a fresh snapshot with caching disabled.

Run `python -m unittest discover -s tests -v` for collection and HTTP tests. GitHub Actions runs the suite and checks the dashboard script. Version tags matching `v*` package the tested source.
