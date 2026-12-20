import requests
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect("storage-2.db")
cursor = conn.cursor()

# Table creation if it doesn't already exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    score REAL NOT NULL,
    UNIQUE(name, score)
)
""")                                        # Assumption 1: JSON structure

conn.commit()

# Data Retrieval
url = "http://127.0.0.1:8080/students"      # Assumption 2: endpoint is /students

try:
    data = requests.get(url, timeout=10)    # Assumption 3: GET method
except requests.exceptions.RequestException as e:
    print("Connection error:", e)
    conn.close()
    exit()

if not data.ok:
    print("Request failed:", data.status_code)
    conn.close()
    exit()

students = data.json()

# Displaying retrieved data
for student in students:
    print(f"Name: {student['name']}\nScore: {student['score']}")

# Data Storage
for student in students:
    cursor.execute("""
        INSERT OR IGNORE INTO students (name, score)
        VALUES (?, ?)
    """, (
        student["name"],
        student["score"]
    ))

conn.commit()

# Data Processing: Calculate Average Score
cursor.execute("SELECT AVG(score) FROM students")
average = cursor.fetchone()[0]

print("\nAverage Student Score:", average)

# Data Retrieval for Visualization
cursor.execute("SELECT name, score FROM students")
records = cursor.fetchall()

names = [record[0] for record in records]
scores = [record[1] for record in records]

# Data Visualization: Bar Chart
plt.bar(names, scores, color="skyblue")

plt.axhline(
    y=average,
    color="red",
    linestyle="--",
    label=f"Average: {average:.2f}"
)

plt.xlabel("Students")
plt.ylabel("Test Scores")
plt.title("Student Test Score Analysis")
plt.legend()
plt.show()

conn.close()
