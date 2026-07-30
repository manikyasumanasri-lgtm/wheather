from flask import Flask, redirect, send_from_directory
from flask_cors import CORS
from .database import engine, Base
from .routes import auth_routes, climate_routes
import os

# Create DB Tables
Base.metadata.create_all(bind=engine)

app = Flask(__name__)

# Add CORS so frontend files can make requests directly
CORS(app)

# Register Blueprints
app.register_blueprint(auth_routes.auth_bp, url_prefix='/auth')
app.register_blueprint(climate_routes.climate_bp, url_prefix='/api')

# Mount the frontend folder to be served by Flask
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'frontend')

@app.route('/frontend/<path:filename>')
def serve_frontend(filename):
    return send_from_directory(FRONTEND_DIR, filename)

@app.route("/")
def serve_website():
    # Automatically redirect to the login page
    return redirect("/frontend/login.html")

