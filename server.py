from flask import Flask, jsonify, render_template
import json, os

app = Flask(__name__)
PATH = os.path.join(os.path.dirname(__file__), "locations.json")

@app.route("/")
def index():
    return render_template("map.html")

@app.route("/location")
def location():
    try:
        return jsonify(json.load(open(PATH)))
    except Exception:
        return jsonify({"error": "no data yet"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)