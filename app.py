import json
import os
from flask import Flask, jsonify, request

app = Flask(__name__)

DATA_FILE = "books.json"


def load_books():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_books(books):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=4)


books = [
    {"id": 1, "title": "ძმები კარამაზოვები", "author": "ფიოდორ დოსტოევსკი", "genre": "დრამა"},
    {"id": 2, "title": "მეტამორფოზა", "author": "ფრანც კაფკა", "genre": "დრამა"},
    {"id": 3, "title": "მდგმური", "author": "ჯემალ ქარჩხაძე", "genre": "დრამა"},
    {"id": 4, "title": "სასიკვდილო იარაღები", "author": "კასანდრა კლერი", "genre": "ფანტასტიკა"},
    {"id": 5, "title": "სმოსელი პირველი", "author": "გურამ დოჩანაშვილი", "genre": "დრამა"},
    {"id": 6, "title": "ქებათა ქება სოლომონისა", "author": "ტონი მორისონი", "genre": "დრამა"},
    {"id": 7, "title": "ბნელია გზა", "author": "გიორგი ხარაიშვილი", "genre": "ფანტასტიკა"}
]

if not os.path.exists(DATA_FILE):
    save_books(books)


@app.route("/books", methods=["GET"])
def get_books():
    return jsonify(load_books())

@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    for book in load_books():
        if book["id"] == book_id:
            return jsonify(book)
    return jsonify({"error": "წიგნი ვერ მოიძებნა"}), 404


@app.route("/books", methods=["POST"])
def add_book():
    data = request.get_json()
    books = load_books()
    new_id = max([b["id"] for b in books], default=0) + 1
    new_book = {
        "id": new_id,
        "title": data.get("title"),
        "author": data.get("author"),
        "genre": data.get("genre")
    }
    books.append(new_book)
    save_books(books)
    return jsonify(new_book), 201


@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    data = request.get_json()
    books = load_books()
    for book in books:
        if book["id"] == book_id:
            book["title"] = data.get("title", book["title"])
            book["author"] = data.get("author", book["author"])
            book["genre"] = data.get("genre", book["genre"])
            save_books(books)
            return jsonify(book)
    return jsonify({"error": "წიგნი ვერ მოიძებნა"}), 404


@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    books = load_books()
    updated_books = [b for b in books if b["id"] != book_id]
    if len(books) == len(updated_books):
        return jsonify({"error": "წიგნი ვერ მოიძებნა"}), 404
    save_books(updated_books)
    return jsonify({"message": "წიგნი წაიშალა"})


@app.route("/books/genre/<string:genre_name>", methods=["GET"])
def get_books_by_genre(genre_name):
    filtered = [b for b in load_books() if b["genre"].lower() == genre_name.lower()]
    return jsonify(filtered)

if __name__ == "__main__":
    app.run(debug=True)