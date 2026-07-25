from flask import Flask, app, render_template, jsonify, request
from config import Config
from mainmenu import mainmenu
app = Flask(__name__)
port = 5000
debug = True

@app.route("/")
def home():
    titulo_web = Config().get_titulo_web()
    options_menu = mainmenu().get_main_menu()
    return render_template("index.html", titulo_web=titulo_web, options_menu=options_menu)

if __name__ == "__main__":
    app.run(port=port, debug=debug)