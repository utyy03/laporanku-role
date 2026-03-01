from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from extensions import db
from models.user import User, RoleEnum
from utils.jwt_utils import generate_token

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()

    if User.query.filter_by(email=data['email']).first():
        return jsonify({"message": "Email sudah terdaftar"}), 400

    try:
        role = RoleEnum(data['role'])  # konversi string ke enum
    except ValueError:
        return jsonify({"message": "Role tidak valid"}), 400

    user = User(
        name=data['nama'],
        email=data['email'],
        password=generate_password_hash(data['password']),
        role=role
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "User berhasil didaftarkan"}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(email=data.get('email')).first()

    if not user or not check_password_hash(user.password, data.get('password')):
        return jsonify({"message": "Email atau password salah"}), 401

    token = generate_token(user.id, user.role)
    return jsonify({"token": token, "role": user.role, "name": user.name}), 200
