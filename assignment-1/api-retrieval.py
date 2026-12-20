import requests
import sqlite3

conn = sqlite3.connect("storage-1.db")
cursor = conn.cursor()

# Table creation if it doesn't already exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    publication_year INTEGER,
    UNIQUE(title, author, publication_year)
)
               """)                                 # Assumption 1: JSON structure

conn.commit()

# Data Retrieval
url = "http://127.0.0.1:8080/movies"                # Assumption 2: endpoint is /movies
try:
    data = requests.get(url, timeout=10)            # Assumption 3: retrieval requires GET method
except requests.exceptions.RequestException as e:
    print("Connection error:", e)
    conn.close()
    exit()

if not data.ok:
    print("Request failed:", data.status_code)
    conn.close()
    exit()

books = data.json()

# Displaying retrieved data
for book in books:
    print(f"Title: {book['title']}\nAuthor: {book['author']}\nPublication Date: {book['publication_year']}")

# Data Storage
for book in books:
    cursor.execute("""
        INSERT OR IGNORE INTO books (title, author, publication_year)
        VALUES (?, ?, ?)
    """, (
        book["title"],
        book["author"],
        book["publication_year"]
        ))

conn.commit()
conn.close()
