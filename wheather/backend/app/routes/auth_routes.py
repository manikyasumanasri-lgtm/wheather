from flask import Blueprint, request, jsonify
from datetime import timedelta

from ..database import db_session
from ..models import User
from ..auth import verify_password, get_password_hash, create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES

auth_bp = Blueprint('auth', __name__)

@auth_bp.route("/signup", methods=["POST"])
def create_user():
    data = request.json
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({"detail": "Username and password required"}), 400
        
    username = data.get('username')
    password = data.get('password')
    
    with db_session() as db:
        db_user = db.query(User).filter(User.username == username).first()
        if db_user:
            return jsonify({"detail": "Username already registered"}), 400
        
        hashed_password = get_password_hash(password)
        new_user = User(username=username, password_hash=hashed_password)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
    return jsonify({"message": "User created successfully"}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    if not data or not data.get('username') or not data.get('password'):
        return jsonify({"detail": "Username and password required"}), 400
        
    username = data.get('username')
    password = data.get('password')
    
    with db_session() as db:
        db_user = db.query(User).filter(User.username == username).first()
        if not db_user or not verify_password(password, db_user.password_hash):
            return jsonify({"detail": "Incorrect username or password"}), 401
            
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": db_user.username}, expires_delta=access_token_expires
        )
        
    return jsonify({"access_token": access_token, "token_type": "bearer"}), 200

