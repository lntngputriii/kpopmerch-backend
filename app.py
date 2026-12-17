
from flask import Flask

from config import Config
from extensions import db, migrate


def create_app():
    app = Flask(__name__)

    # Memuat konfigurasi dari config.py
    app.config.from_object(Config)

    # Menghubungkan database dan migration ke Flask
    db.init_app(app)
    migrate.init_app(app, db)

    # Mengimpor model dan routes
    from models import User, Category, Product, Order, OrderItem
    from routes import register_routes

    # Mendaftarkan semua endpoint API
    register_routes(app)

    return app


app = create_app()