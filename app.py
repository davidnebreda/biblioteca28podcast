from flask import Flask, app, render_template, jsonify, request
app = Flask(__name__)
port = 5000
debug = True

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(port=port, debug=debug)