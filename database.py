from config import Config
import sqlite3

class DataBase:
    def __init__(self):
        self.config = Config()
        self.ruta_db = self.config.get_ruta_db()
        self.conn = sqlite3.connect(self.ruta_db)
        print(f"Connected to database at {self.conn}")
        self.cursor = self.conn.cursor()

    def get_last_show(self):
        self.consulta = f"""SELECT b_shows.idshow, b_shows.titulo, b_shows.extracto, b_shows.imagen, b_shows.pub_date, b_shows.audio FROM b_shows WHERE b_shows.idpodcast=1 ORDER BY b_shows.pub_date DESC LIMIT 1"""
        print(f"Executing query: {self.consulta}")
        self.cursor.execute(self.consulta)
        results = self.cursor.fetchone()
        print(f"Results: {results}")
        self.cerrar_conexion()
        return results

    def cerrar_conexion(self):
        self.conn.close()