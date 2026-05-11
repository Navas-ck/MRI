import sqlite3

# Connect to your database file
conn = sqlite3.connect("brain_mri.db")
cursor = conn.cursor()

# List all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
print("Tables:", tables)

# View all users
cursor.execute("SELECT * FROM users;")
print("Users:")
for row in cursor.fetchall():
    print(row)

# View all scan history
cursor.execute("SELECT * FROM scan_history;")
print("\nScan History:")
for row in cursor.fetchall():
    print(row)

conn.close()
