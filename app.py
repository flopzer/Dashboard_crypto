from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome to the Crypto Dashboard!"


if __name__ == "__main__":
    # Local only: debug mode must never be exposed on the network
    app.run(host="127.0.0.1", port=5000, debug=True)
