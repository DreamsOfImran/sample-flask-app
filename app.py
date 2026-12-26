import os

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    version = os.environ.get("APP_VERSION", "dev")
    return f"""<!DOCTYPE html>
    <html>
    <body style="text-align:center; padding:50px;">
        <h1>Sample Flask App</h1>
        <h2>Version: {version}<h2>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
