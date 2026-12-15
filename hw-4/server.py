from flask import Flask, jsonify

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


if __name__ == "__main__":
    app.run(debug=True, port=5000)
