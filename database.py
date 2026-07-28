from config import Config
import mariadb

class DataBase:
    def __init__(self):
        self.config = Config()
        self.conn = mariadb.connect(
            user=self.config.get_db_user(),
            password=self.config.get_db_password(),
            host=self.config.get_db_host(),
            port=self.config.get_db_port(),
            database=self.config.get_db_name()
        )
        # print(f"Connected to database at {self.conn}")
        self.cursor = self.conn.cursor()

    def get_last_show(self):
        self.consulta = f"""SELECT * FROM b_lastshow"""
        print(f"Executing query: {self.consulta}")
        self.cursor.execute(self.consulta)
        results = self.cursor.fetchone()
        print(f"Results: {results}")
        self.cerrar_conexion()
        return results

    def cerrar_conexion(self):
        self.conn.close()