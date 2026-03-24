from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
CORS(app)

# DATABASE
conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()

# TABLES
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT,
    password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    description TEXT,
    location TEXT,
    type TEXT,
    image TEXT
)
""")

conn.commit()

@app.route("/")
def home():
    return "Backend is running"

# SMART MATCHING
def is_similar(text1, text2):
    return text1.lower() in text2.lower() or text2.lower() in text1.lower()

# REGISTER
@app.route("/api/register", methods=["POST"])
def register():
    data = request.json
    hashed = generate_password_hash(data["password"])

    cursor.execute("INSERT INTO users (email, password) VALUES (?, ?)",
                   (data["email"], hashed))
    conn.commit()

    return jsonify({"message": "User registered"})

# LOGIN
@app.route("/api/login", methods=["POST"])
def login():
    data = request.json

    cursor.execute("SELECT * FROM users WHERE email=?", (data["email"],))
    user = cursor.fetchone()

    if user and check_password_hash(user[2], data["password"]):
        return jsonify({"message": "Login success"})

    return jsonify({"error": "Invalid credentials"}), 401

# ADD ITEM
@app.route("/api/items", methods=["POST"])
def add_item():
    data = request.json

    # SMART CHECK
    cursor.execute("SELECT title FROM items")
    existing = cursor.fetchall()

    for item in existing:
        if is_similar(data["title"], item[0]):
            return jsonify({
                "message": "Similar item already exists! Check items list."
            })

    cursor.execute("""
        INSERT INTO items (title, description, location, type, image)
        VALUES (?, ?, ?, ?, ?)
    """, (
        data["title"],
        data["description"],
        data["location"],
        data["type"],
        data.get("image", "")
    ))

    conn.commit()
    return jsonify({"message": "Item added"})

# GET ITEMS
@app.route("/api/items", methods=["GET"])
def get_items():
    cursor.execute("SELECT * FROM items")
    rows = cursor.fetchall()

    items = []
    for row in rows:
        items.append({
            "id": row[0],
            "title": row[1],
            "description": row[2],
            "location": row[3],
            "type": row[4],
            "image": row[5]
        })

    return jsonify(items)

# DELETE ITEM
@app.route("/api/items/<int:id>", methods=["DELETE"])
def delete_item(id):
    cursor.execute("DELETE FROM items WHERE id=?", (id,))
    conn.commit()
    return jsonify({"message": "Deleted"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)