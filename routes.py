
from flask import request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

from extensions import db
from models import User


def register_routes(app): #fungsi daftarin alamat API ke flask

    @app.route("/")
    def home():
        return "Welcome to KpopMerch API!"

    @app.route("/register", methods=["POST"]) 
    #alamat API utk registrasi, endpoint HANYA NERIMA POST
    def register(): 
    #nah fungsi didalem ini yg dijalanin kalo endpoint  dipanggil
    #pake POST karna KIRIM/BUAT data user baru ke server
    #GET itu AMBIL
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "message": "Request body must be valid JSON"
            }), 400
        #kaya harus diisi?
        #400 bad request

        username = data.get("username")
        first_name = data.get("first_name")
        last_name = data.get("last_name")
        email = data.get("email")
        password = data.get("password")

        #ambil nilai dari username pada json, terus simpan ke var username
        

        if not all([username, first_name, last_name, email, password]):
            return jsonify({
                "message": "All fields are required"
            }), 400
        #pastiin kalo semua udh diisi 


        existing_user = User.query.filter(
            (User.username == username) | (User.email == email)
        ).first()
        #pastiin ini udh ada yg pake belum?

        if existing_user:
            return jsonify({
                "message": "Username or email already exists"
            }), 409
        #kalo udh ada yg pake, kasih tau usernya.
        #409 itu conflickt


        password_hash = generate_password_hash(password)
        #biar password ga dibaca orang

        new_user = User(
            username=username,
            first_name=first_name,
            last_name=last_name,
            email=email,
            password_hash=password_hash
        )
        #ini kalo buat objek user baru pake model user di models.py

        db.session.add(new_user)
        #masukin objek user baru ke dalam session sqlalchemy
        #kaya ambil jajan trs masukin ke keranjang belum dibayar

        db.session.commit()
        #mastiin kalo data user udh tersimpan di database

        return jsonify({
            "message": "User registered successfully",
            "user": {
                "id": new_user.id,
                "username": new_user.username,
                "email": new_user.email
            }
        }), 201
        #kirim respon ke postman 201 artinya suces/created

    @app.route("/login", methods=["POST"])
    #nambah endpoint utk login pake POST buat KIRIM
    
    def login():
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "message": "Request body must be valid JSON"
            }), 400

        username = data.get("username")
        password = data.get("password")

        if not all([username, password]):
            return jsonify({
                "message": "Username and password are required"
            }), 400

        user = User.query.filter_by(username=username).first()

        if not user or not check_password_hash(user.password_hash, password):
            return jsonify({
                "message": "Invalid username or password"
            }), 401

        return jsonify({
            "message": "Login successful",
            "user": {
                "id": user.id,
                "username": user.username,
                "email": user.email
            }
        }), 200