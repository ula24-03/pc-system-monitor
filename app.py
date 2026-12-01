from flask import Flask, jsonify, render_template

from metrics import collect_stats

app = Flask(__name__)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/stats")
def stats():
    response = jsonify(collect_stats())
    response.cache_control.no_store = True
    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=False)
