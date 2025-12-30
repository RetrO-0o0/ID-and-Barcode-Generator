import sqlite3 as sql

con = sql.connect("ID.db")
cur = con.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS id (
                    row_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    code VARCHAR(100) NOT NULL,
                    description VARCHAR(100) NOT NULL
            )""")

con.commit()