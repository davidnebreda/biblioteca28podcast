from flask import Flask, app, render_template, jsonify, request
from config import Config
app = Flask(__name__)
port = 5000
debug = True

@app.route("/")
def home():
    titulo_web = Config().get_titulo_web()
    return render_template("index.html", titulo_web=titulo_web)

if __name__ == "__main__":
    app.run(port=port, debug=debug)