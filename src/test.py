import sqlite3 as sql

con = sql.connect("material.db")
cur = con.cursor()
print("Creating an id\n")
argument = "product_templates"
results = cur.execute(f"SELECT * FROM {argument}").fetchall()
print(cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall())

for row in results:
    print(" | ".join(str(col) for col in row))

choice = str(input("Enter your choice: "))

print(cur.execute(f"SELECT * FROM product_templates WHERE product_template_row = '{choice}'").fetchone())

con.close()