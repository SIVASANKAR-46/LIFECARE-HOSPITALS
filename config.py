import os

class Config:
    # Secret key for session management and flash messages
    SECRET_KEY = 'super-secret-key-for-mini-project'
    
    # Path to your SQLite database (matches your database/database.db structure)
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'database', 'database.db')
    
    # Disables overhead warnings
    SQLALCHEMY_TRACK_MODIFICATIONS = False