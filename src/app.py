from flask import Flask, render_template, request, jsonify
import socket

app = Flask(__name__)


@app.route("/")
def index():
        return "WORKING ON DOCKER"


@app.route("/check", methods=["POST"])
def checker():
    data = request.get_json()  # get JSON body
    name = data.get("name", "Guest")  # default to "Guest" if no name
    return jsonify({"message": f"Hello, {name}! Welcome 🎉"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
