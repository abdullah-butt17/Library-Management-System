from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from backend import Library
import pandas as pd
from io import BytesIO

app = Flask(__name__)
app.secret_key = "supersecretkey"

library = Library()

@app.route("/")
def index():
    books = library.book_collection[-5:]  # show last 5 books
    total_books = len(library.book_collection)
    return render_template("index.html", books=books, total_books=total_books)

@app.route("/books")
def view_books():
    return render_template("index.html", books=library.book_collection, total_books=len(library.book_collection))

@app.route("/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        name = request.form.get("name")
        author = request.form.get("author")
        year = int(request.form.get("year"))
        publisher = request.form.get("publisher")
        if name and author and publisher:
            library.add_book(name, author, year, publisher)
            flash(f"✅ '{name}' added successfully!", "success")
            return redirect(url_for("view_books"))
        else:
            flash("Please fill all fields!", "danger")
    return render_template("add.html")

@app.route("/update/<int:id>", methods=["GET", "POST"])
def update_book(id):
    book = library.get_book_by_id(id)
    if not book:
        flash("Book not found!", "danger")
        return redirect(url_for("view_books"))

    if request.method == "POST":
        name = request.form.get("name")
        author = request.form.get("author")
        year = int(request.form.get("year"))
        publisher = request.form.get("publisher")
        library.update_book(id, name, author, year, publisher)
        flash(f"✅ '{name}' updated successfully!", "success")
        return redirect(url_for("view_books"))

    return render_template("update.html", book=book)

@app.route("/delete/<int:id>", methods=["POST"])
def delete_book(id):
    if library.delete_book(id):
        flash("🗑️ Book deleted!", "warning")
    else:
        flash("Book not found!", "danger")
    return redirect(url_for("view_books"))

@app.route("/search", methods=["GET", "POST"])
def search():
    query = request.form.get("query") if request.method == "POST" else request.args.get("query")
    results = library.search_books(query) if query else []
    return render_template("search.html", results=results, query=query or "")


@app.route("/download")
def download_csv():
    df = library.to_dataframe()
    buffer = BytesIO()
    df.to_csv(buffer, index=False)
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name="library.csv", mimetype="text/csv")

if __name__ == "__main__":
    
    app.run(debug=True)
