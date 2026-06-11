
class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///database.db"    # DATABASE CONFIGURATION
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SECRET_KEY = "secret123"   # FLASK SECRET KEY

    JWT_SECRET_KEY = "jwt-secret-key"   # JWT AUTHENTICATION
    