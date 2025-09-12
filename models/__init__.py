from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

def init_models():
    from .user import User
    from .book import Book
    return User, Book


__all__ = ['db', 'init_models']