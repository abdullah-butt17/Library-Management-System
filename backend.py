import pandas as pd
import json
import os

DATA_FILE = "library.json"

class Book:
    def __init__(self, book_id, name, author, year, publisher):
        self.id = book_id
        self.name = name
        self.author = author
        self.year = year
        self.publisher = publisher

    def to_dict(self):
        return {
            "ID": self.id,
            "Name": self.name,
            "Author": self.author,
            "Year": self.year,
            "Publisher": self.publisher
        }

class Library:
    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file
        self.book_collection = []
        self.id_counter = 1
        self.load_data()

    def add_book(self, name, author, year, publisher):
        book = Book(self.id_counter, name, author, year, publisher)
        self.book_collection.append(book)
        self.id_counter += 1
        self.save_data()
        return book

    def get_book_by_id(self, book_id):
        return next((b for b in self.book_collection if b.id == book_id), None)

    def update_book(self, book_id, name=None, author=None, year=None, publisher=None):
        book = self.get_book_by_id(book_id)
        if not book:
            return None
        if name:
            book.name = name
        if author:
            book.author = author
        if year:
            book.year = year
        if publisher:
            book.publisher = publisher
        self.save_data()
        return book

    def delete_book(self, book_id):
        before = len(self.book_collection)
        self.book_collection = [b for b in self.book_collection if b.id != book_id]
        after = len(self.book_collection)
        self.save_data()
        return before != after

    def search_books(self, query):
        return [
            b for b in self.book_collection
            if query.lower() in b.name.lower() or query.lower() in b.author.lower()
        ]

    def to_dataframe(self):
        return pd.DataFrame([b.to_dict() for b in self.book_collection])

    def save_data(self):
        data = {
            "books": [b.to_dict() for b in self.book_collection],
            "id_counter": self.id_counter
        }
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def load_data(self):
        if not os.path.exists(self.data_file):
            return
        with open(self.data_file, "r", encoding="utf-8") as f:
            data = json.load(f)
            for item in data.get("books", []):
                book = Book(
                    item["ID"],
                    item["Name"],
                    item["Author"],
                    item["Year"],
                    item["Publisher"]
                )
                self.book_collection.append(book)
            self.id_counter = data.get("id_counter", len(self.book_collection) + 1)
