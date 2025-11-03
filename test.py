import sqlite3

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_name TEXT NOT NULL,
        command TEXT NOT NULL,
        status TEXT NOT NULL
    )
""")

cursor.execute("INSERT INTO tasks (task_name, command, status) VALUES (?, ?, ?)",
               ("Backup Logs", "copy logs.txt backup.txt", "pending"))
cursor.execute("INSERT INTO tasks (task_name, command, status) VALUES (?, ?, ?)",
               ("Generate Report", "read data.db report.txt", "pending"))

conn.commit()
conn.close()
print("Sample tasks inserted into tasks.db")
