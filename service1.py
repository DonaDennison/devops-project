from pathlib import Path

from flask import Flask, jsonify


app = Flask(__name__)
STATE_FILE = Path(__file__).with_name("service-state.txt")


@app.route("/")
def home():
    return jsonify(
        message="Resilient Chaos Engineering demonstration service",
        health_endpoint="/health"
    ), 200


@app.route("/health")
def health():
    try:
        state = STATE_FILE.read_text(encoding="utf-8").strip()

        return jsonify(
            status="healthy",
            state=state
        ), 200

    except FileNotFoundError:
        # The service handles the missing file gracefully.
        return jsonify(
            status="degraded",
            message="The state file is temporarily unavailable",
            handled=True
        ), 503


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )