from flask import Flask, app, render_template, jsonify, request
from config import Config
from mainmenu import mainmenu
from database import DataBase
app = Flask(__name__)
port = 5000
debug = True

@app.route("/")
def home():
    titulo_web = Config().get_titulo_web()
    options_menu = mainmenu().get_main_menu()
    shows = DataBase().get_last_show()
    return render_template("index.html", titulo_web=titulo_web, options_menu=options_menu, shows=shows)

if __name__ == "__main__":
    app.run(port=port, debug=debug)