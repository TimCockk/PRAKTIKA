from models import db
from models.book import Book


class BookRepository:

    @staticmethod
    def find_by_id(book_id):
        return Book.query.get(book_id)

    @staticmethod
    def find_all():
        return Book.query.all()

    @staticmethod
    def save(book):
        db.session.add(book)
        db.session.commit()
        return book

    @staticmethod
    def delete(book):
        db.session.delete(book)
        db.session.commit()