from dotenv import load_dotenv
import os


class Config:
    def __init__(self):
        load_dotenv("./.env")

    def get_titulo_web(self):
        return os.getenv("TITULO_WEB", "Entre Líneas - Podcast de Literatura")
    
    def get_db_user(self):
        return os.getenv("DB_USER", "root")

    def get_db_password(self):
        return os.getenv("DB_PASSWORD", "")

    def get_db_host(self):
        return os.getenv("DB_HOST", "localhost")

    def get_db_port(self):
        return int(os.getenv("DB_PORT", 3306))

    def get_db_name(self):
        return os.getenv("DB_NAME", "biblioteca28")
        