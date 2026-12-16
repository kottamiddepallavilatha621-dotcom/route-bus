from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Demo data. Replace this with a database and live GPS data for a real deployment.
BUSES = [
    {
        "id": 1,
        "number": "10A",
        "route": "Railway Station → Benz Circle",
        "current_location": "Governorpet",
        "next_stop": "Benz Circle",
        "eta_minutes": 8,
        "status": "On time"
    },
    {
        "id": 2,
        "number": "5",
        "route": "PNBS → Kanuru",
        "current_location": "Poranki",
        "next_stop": "Kanuru",
        "eta_minutes": 14,
        "status": "Delayed"
    },
    {
        "id": 3,
        "number": "38",
        "route": "Autonagar → Railway Station",
        "current_location": "Ramavarappadu",
        "next_stop": "Benz Circle",
        "eta_minutes": 5,
        "status": "On time"
    }
]

ALERTS = [
    {
        "id": 1,
        "bus_number": "5",
        "message": "Bus 5 is running approximately 10 minutes late.",
        "type": "warning"
    },
    {
        "id": 2,
        "bus_number": "38",
        "message": "Bus 38 is approaching Benz Circle.",
        "type": "info"
    }
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/buses", methods=["GET"])
def get_buses():
    """Return all buses, or filter by a bus number."""
    bus_number = request.args.get("number", "").strip().lower()
    if bus_number:
        result = [bus for bus in BUSES if bus_number in bus["number"].lower()]
    else:
        result = BUSES
    return jsonify(result)


@app.route("/api/alerts", methods=["GET"])
def get_alerts():
    return jsonify(ALERTS)


@app.route("/api/buses/<int:bus_id>", methods=["GET"])
def get_bus(bus_id):
    for bus in BUSES:
        if bus["id"] == bus_id:
            return jsonify(bus)
    return jsonify({"error": "Bus not found"}), 404


if __name__ == "__main__":
    # Local development server. For deployment, use a production WSGI server.
    app.run(host="127.0.0.1", port=5000, debug=True)
