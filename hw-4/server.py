from pathlib import Path

from dotenv import dotenv_values
from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/")
def server_info():
    return "My server"


@app.route("/author")
def author():
    author_info = {
        "name": "Stas",
        "course": 3,
        "age": 21,
    }
    return jsonify(author_info)


@app.route("/sum")
def runner():
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    if a is None or b is None:
        return jsonify({"error": "a and b must be integers"}), 400
    return jsonify({"sum": a + b})


def get_port():
    config = dotenv_values(Path(__file__).with_name(".env"))
    return int(config.get("PORT") or 5000)


if __name__ == "__main__":
    app.run(debug=True, port=get_port())
