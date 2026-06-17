from flask import Flask, render_template, jsonify
from database import get_latest_sensor_data, get_dashboard_stats


app = Flask(__name__)


@app.route("/")
def home():
    records = get_latest_sensor_data()
    stats = get_dashboard_stats()
    return render_template("index.html", records=records, stats=stats)


@app.route("/api/sensor-data")
def api_sensor_data():
    records = get_latest_sensor_data()
    return jsonify(records)


@app.route("/api/stats")
def api_stats():
    stats = get_dashboard_stats()
    return jsonify(stats)


if __name__ == "__main__":
    app.run(debug=True)