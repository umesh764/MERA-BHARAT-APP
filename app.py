import os
import sqlite3
from flask import Flask, request, render_template, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Production में इसे strong और secret रखें

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "Database", "database.db")

def init_db():
    if not os.path.exists(os.path.join(BASE_DIR, "Database")):
        os.makedirs(os.path.join(BASE_DIR, "Database"))
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                identifier TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS search_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                url TEXT NOT NULL
            )
        ''')
        conn.commit()

def search_database(query):
    try:
        with sqlite3.connect(db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT title, url FROM search_items WHERE LOWER(title) LIKE ?", ('%' + query.lower() + '%',))
            raw_results = cursor.fetchall()
            results = []
            for title, url in raw_results:
                if not url.startswith("http"):
                    url = "https://" + url
                results.append((title, url))
            return results
    except sqlite3.Error as e:
        print("SQLite Error:", e)
        return []
    except Exception as e:
        print(f"Error searching database: {e}")
        return []

def validate_user(identifier, password):
    try:
        with sqlite3.connect(db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT password FROM users WHERE identifier = ?", (identifier,))
            row = cursor.fetchone()
            if row:
                stored_password = row[0]
                return check_password_hash(stored_password, password)
            else:
                return False
    except sqlite3.Error as e:
        print("SQLite Error:", e)
        return False

@app.route("/register", methods=["GET", "POST"])
def register():
    if 'username' in session:
        return redirect(url_for("index"))
    error = None
    if request.method == "POST":
        identifier = request.form.get("identifier", "").strip()
        password = request.form.get("password", "").strip()

        if not identifier or not password:
            error = "Identifier और password दोनों चाहिए।"
        else:
            try:
                with sqlite3.connect(db_path) as conn:
                    cursor = conn.cursor()
                    cursor.execute("SELECT * FROM users WHERE identifier = ?", (identifier,))
                    if cursor.fetchone():
                        error = "Identifier पहले से exist करता है।"
                    else:
                        hashed_password = generate_password_hash(password)
                        cursor.execute("INSERT INTO users (identifier, password) VALUES (?, ?)", (identifier, hashed_password))
                        conn.commit()
                        return redirect(url_for("login"))
            except sqlite3.Error as e:
                print("SQLite Error:", e)
                error = "कुछ गड़बड़ हुई है, दोबारा कोशिश करें।"

    return render_template("register.html", error=error)

@app.route("/login", methods=["GET", "POST"])
def login():
    if 'username' in session:
        return redirect(url_for("index"))
    error = None
    if request.method == "POST":
        identifier = request.form.get("identifier", "").strip()
        password = request.form.get("password", "").strip()
        if validate_user(identifier, password):
            session['username'] = identifier
            return redirect(url_for("index"))
        else:
            error = "Invalid identifier या password।"
    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.pop('username', None)
    return redirect(url_for("login"))

@app.route('/pages/ramji_shamji')
def ramji_shamji():
    return render_template('ramji_shamji.html')

@app.route('/pages/<page_name>')
def pages(page_name):
    try:
        return render_template(f'{page_name}.html')
    except Exception as e:
        return f"Page not found: {e}", 404

@app.route("/", methods=["GET", "POST"])
def index():
    if 'username' not in session:
        return redirect(url_for("register"))  # <-- yeh line change karo

    query = ""
    results = []

    if request.method == "POST":
        query = request.form.get("query", "").strip()
        if query:
            results = search_database(query)

    return render_template("index.html", query=query, results=results, username=session.get('username'))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
