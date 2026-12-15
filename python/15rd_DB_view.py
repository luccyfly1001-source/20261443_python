cur. execute("SELECT id, name, score FROM student")
row = cur.fetchall()

for row in rows:
    print(row)

conn.close()
