import csv
import sqlite3

conn = sqlite3.connect("storage-3.db")
cursor = conn.cursor()

# Table creation if it doesn't already exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
)
""")                                        # Assumption 1: CSV contains name and email columns

conn.commit()

# Data Retrieval: Read CSV file
filename = "users.csv"

try:
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        users = list(reader)

except FileNotFoundError:
    print("CSV file not found!")
    conn.close()
    exit()

# Displaying retrieved data
for user in users:
    print(f"Name: {user['name']}\nEmail: {user['email']}")

# Data Storage
for user in users:
    cursor.execute("""
        INSERT OR IGNORE INTO users (name, email)
        VALUES (?, ?)
    """, (
        user["name"],
        user["email"]
    ))

conn.commit()

print("\nCSV data imported successfully!")

# Displaying stored data from SQLite
cursor.execute("SELECT * FROM users")
records = cursor.fetchall()

print("\nUsers stored in database:")

for record in records:
    print(f"ID: {record[0]}\nName: {record[1]}\nEmail: {record[2]}\n")

conn.close()
