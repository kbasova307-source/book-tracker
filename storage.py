import json
import os
from models import Book

DATA_FILE = "books.json"

def load_books():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [Book.from_dict(item) for item in data]

def save_books(books):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([b.to_dict() for b in books], f, ensure_ascii=False, indent=2)

def add_book(book):
    books = load_books()
    for b in books:
        if b.author == book.author and b.title == book.title:
            return False
    books.append(book)
    save_books(books)
    return True

def delete_book(index):
    books = load_books()
    if 0 <= index < len(books):
        removed = books.pop(index)
        save_books(books)
        return removed
    return None

def get_all_books():
    return load_books()