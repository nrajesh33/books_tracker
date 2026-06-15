import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Database initialization helper
def init_db():
    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            status TEXT NOT NULL,
            rating INTEGER
        )
    ''')
    conn.commit()
    conn.close()

# Route: View all books
@app.route('/')
def index():
    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    all_books = cursor.fetchall()
    conn.close()
    return render_template('index.html', books=all_books)

# Route: Add a new book
@app.route('/add', methods=['POST'])
def add_book():
    title = request.form.get('title')
    author = request.form.get('author')
    status = request.form.get('status')
    rating = request.form.get('rating')
    
    # Convert rating to integer if it exists, else None
    rating = int(rating) if rating else None

    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO books (title, author, status, rating) VALUES (?, ?, ?, ?)",
        (title, author, status, rating)
    )
    conn.commit()
    conn.close()
    
    return redirect(url_for('index'))

# Route: Delete a book
@app.route('/delete/<int:book_id>')
def delete_book(book_id):
    conn = sqlite3.connect('books.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()  # Ensure the database/table exists before running
    app.run(debug=True)