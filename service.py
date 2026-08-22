from pathlib import Path

from flask import Flask, jsonify


app = Flask(__name__)
STATE_FILE = Path(__file__).with_name("service-state.txt")


@app.route("/")
def home():
    return jsonify(
        message="Chaos Engineering demonstration service",
        health_endpoint="/health"
    ), 200


@app.route("/health")
def health():
    # This intentionally has no error handling.
    # If the state file disappears, Flask returns HTTP 500.
    state = STATE_FILE.read_text(encoding="utf-8").strip()

    return jsonify(
        status="healthy",
        state=state
    ), 200


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )