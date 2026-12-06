
import sqlite3
import os

print("Current working directory:", os.getcwd())

connection = sqlite3.connect("course_registration.db")
cursor = connection.cursor()

cursor.execute("PRAGMA database_list")
print("Database location:", cursor.fetchall())

cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print("Tables:", cursor.fetchall())

cursor.execute("PRAGMA table_info(courses)")
columns = cursor.fetchall()

print("Course table columns:")
for column in columns:
    print(column)

cursor.close()
connection.close()
