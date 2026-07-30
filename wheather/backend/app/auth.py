import os
from datetime import datetime, timedelta
import jwt
from passlib.context import CryptContext
from functools import wraps
from flask import request, jsonify

# Secret key for JWT
SECRET_KEY = os.getenv("SECRET_KEY", "super-secret-key-for-climate-app")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 # 24 hours

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        # Check Authorization header
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            if auth_header.startswith("Bearer "):
                token = auth_header.split(" ")[1]
        
        if not token:
            return jsonify({"detail": "Token is missing"}), 401
            
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            current_username = payload.get("sub")
            if not current_username:
                return jsonify({"detail": "Token is invalid"}), 401
        except jwt.ExpiredSignatureError:
            return jsonify({"detail": "Token has expired"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"detail": "Token is invalid"}), 401
            
        return f(current_username, *args, **kwargs)
    return decorated
