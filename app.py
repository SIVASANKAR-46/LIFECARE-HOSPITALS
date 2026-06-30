import sys
import os
from flask import Flask
from models.db_models import db
from routes.routes import main

def create_app():
    """
    Application Factory Engine
    Initializes and binds the core framework configurations for AuraCare EHR.
    """
    app = Flask(__name__)
    
    # 📁 Core Database Configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # 🔑 Cryptographic Encryption Keys 
    app.config['SECRET_KEY'] = 'super-secure-medical-key-99887'
    
    # 🔄 Bind Database Instance to the Flask App Workspace
    db.init_app(app)
    
    # 🌐 Register the Blueprint Web Address Routing Systems
    app.register_blueprint(main)
    
    return app

if __name__ == "__main__":
    app = create_app()
    # Runs the local development server context on port 5000 with live reload
    app.run(debug=True, port=5000)