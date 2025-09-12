from flask import Blueprint, request, jsonify
from services.book_service import BookService

# Создаем Blueprint для группировки роутов
book_bp = Blueprint('books', __name__)
book_service = BookService()

@book_bp.route('/books', methods=['GET'])
def get_books():
    books = book_service.get_all_books()
    return jsonify([{
        'id': book.id,
        'title': book.title,
        'author': book.author,
        'publication_year': book.publication_year
    } for book in books])

@book_bp.route('/books', methods=['POST'])
def create_book():
    data = request.get_json()
    try:
        new_book = book_service.create_book(data)
        return jsonify({
            'id': new_book.id,
            'title': new_book.title,
            'author': new_book.author
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400