
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy() #buat objek database yg nnt dipake models.py
migrate = Migrate() #buat objek utk mengelola migrasi database
