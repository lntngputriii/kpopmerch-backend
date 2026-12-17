
from extensions import db #ambil database dari extensions.py


class User(db.Model): #definisi model yg akan di buat di database
    __tablename__ = "users" #nama tabel di database

    id = db.Column(db.Integer, primary_key=True) #kolom id sebagai primary key
    username = db.Column(db.String(80), unique=True, nullable=False) #kolom username dengan nilai unik dan tidak boleh kosong
    first_name = db.Column(db.String(100), nullable=False) #kolom first_name dengan panjang maksimal 100 karakter dan tidak boleh kosong
    last_name = db.Column(db.String(100), nullable=False) #sama kaya diats
    email = db.Column(db.String(120), unique=True, nullable=False) 
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    #unique=TRUE itu HARUS UNIK
    #nullable=FALSE itu TIDAK BOLEH KOSONG


class Category(db.Model):
    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text, nullable=True)


class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    category_id = db.Column(
        db.Integer,
        db.ForeignKey("categories.id"), # SETIAP PRODUK HARUS TERHUBUNG dg kategori di tabel categories
        nullable=False
    )
    name = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True)
    price = db.Column(db.Numeric(12, 2), nullable=False) 
    stock = db.Column(db.Integer, nullable=False, default=0)

    #numeric(12,2) itu maks 12 digit, 2 digit di belakang koma


class Order(db.Model):
    __tablename__ = "orders"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )
    total_price = db.Column(db.Numeric(12, 2), nullable=False)
    status = db.Column(db.String(30), nullable=False, default="pending")
    created_at = db.Column(db.DateTime, server_default=db.func.now())


class OrderItem(db.Model):
    __tablename__ = "order_items"

    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(
        db.Integer,
        db.ForeignKey("orders.id"),
        nullable=False
    )
    product_id = db.Column(
        db.Integer,
        db.ForeignKey("products.id"),
        nullable=False
    )
    quantity = db.Column(db.Integer, nullable=False)
    subtotal = db.Column(db.Numeric(12, 2), nullable=False)
