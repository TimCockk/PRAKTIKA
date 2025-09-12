from repositories.book_repository import BookRepository
from models.book import Book


class BookService:

    def __init__(self):
        self.book_repository = BookRepository()

    def get_book_by_id(self, book_id):
        return self.book_repository.find_by_id(book_id)

    def get_all_books(self):
        return self.book_repository.find_all()

    def create_book(self, book_data):

        new_book = Book(
            title=book_data['title'],
            author=book_data['author'],
            publication_year=book_data.get('publication_year'),
            user_id=book_data['user_id']
        )
        return self.book_repository.save(new_book)

    def update_book(self, book_id, book_data):
        book = self.get_book_by_id(book_id)
        if book:
            book.title = book_data.get('title', book.title)
            book.author = book_data.get('author', book.author)
            book.publication_year = book_data.get('publication_year', book.publication_year)
            return self.book_repository.save(book)
        return None

    def delete_book(self, book_id):
        book = self.get_book_by_id(book_id)
        if book:
            self.book_repository.delete(book)
            return True
        return False