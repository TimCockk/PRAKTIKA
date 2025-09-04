import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev')
    SQLALCHEMY_DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql+pymysql://username:password@localhost/db_name')
    SQLALCHEMY_TRACK_MODIFICATIONS = False