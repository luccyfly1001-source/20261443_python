import sqlite3

conn = sqlite3.connect("school.db")
cur = conn.cursor()

cur.execute("DELETE FROM student WHERE id <= 9")
conn.commit()

rows = cur.execute("SELECT name, score, address FROM student").fetchall()
out = (
    f"{rows[0][0]}({rows[0][2]}), "
    f"{rows[1][0]}({rows[1][2]}),"
    f"{rows[2][0]}({rows[2][2]}), "
    f"{rows[3][0]}({rows[3][1]},{rows[3][2]}), "
    f"{rows[4][0]}({rows[4][1]}, {rows[4][2]})"
)
print(out)

conn.close()