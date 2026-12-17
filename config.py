
import os #baca environment variable
from dotenv import load_dotenv #baca file .env

load_dotenv() #load file .env ke environment variable

class Config: #simpan konfigurasi aplikasi
    SECRET_KEY = os.getenv("SECRET_KEY") #ambil dari env

    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")

    SQLALCHEMY_TRACK_MODIFICATIONS = False
