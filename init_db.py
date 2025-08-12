import sqlite3

conn = sqlite3.connect('todo.db')
cur = conn.cursor()

cur.execute("ALTER TABLE todo ADD COLUMN tanggal_selesai TEXT")

conn.commit()
conn.close()

print("Kolom tanggal_selesai berhasil ditambahkan.")

