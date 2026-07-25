from dotenv import load_dotenv
import os


class Config:
    def __init__(self):
        load_dotenv("./.env")

    def get_titulo_web(self):
        return os.getenv("TITULO_WEB", "Entre Líneas - Podcast de Literatura")
        