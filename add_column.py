import sqlite3

conn = sqlite3.connect('todo.db')
cur = conn.cursor()

try:
    cur.execute("ALTER TABLE todo ADD COLUMN tanggal_selesai TEXT")
    print("Kolom 'tanggal_selesai' berhasil ditambahkan.")
except sqlite3.OperationalError as e:
    print("Error:", e)

conn.commit()
conn.close()
