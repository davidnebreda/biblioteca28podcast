from dotenv import load_dotenv
import os


class Config:
    def __init__(self):
        load_dotenv("./.env")

    def get_titulo_web(self):
        return os.getenv("TITULO_WEB", "Entre Líneas - Podcast de Literatura")
    
    def get_ruta_db(self):
        return os.getenv("RUTA_DB", "./db9220/biblio28.db")
        