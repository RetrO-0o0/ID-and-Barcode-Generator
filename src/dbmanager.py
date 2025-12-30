import sqlite3 as sql
from typing import Optional, List, Tuple, Any

class DBManager:
    def __init__(self):
        self.VALID_TABLES = {
            "product_types",
            "product_templates",
            "product_fabrics",
            "product_colors",
            "product_sizes",
            "product_customizations",
            "id"
        }
        self.ID_DB_NAME = "ID.db"
        self.MATERIAL_DB_NAME = "material.db"


    def list_materials(self, table_name : str) -> List[tuple]:
        if table_name not in self.VALID_TABLES:
            raise ValueError("Invalid Table Name")

        con = sql.connect(self.MATERIAL_DB_NAME)
        cur = con.cursor()
        results = cur.execute(f"SELECT * FROM {table_name}").fetchall()
        con.close()

        return results


    def list_specific_material(self, table_name : str, column : str, rowid : int) -> Tuple[Optional[tuple], int]:
        if table_name not in self.VALID_TABLES:
            raise ValueError("Invalid Table Name")

        con = sql.connect(self.MATERIAL_DB_NAME)
        cur = con.cursor()

        results = cur.execute(f"SELECT * FROM {table_name} WHERE {column} = ?", (rowid,)).fetchone()

        last_rowid = int(cur.execute(f"SELECT MAX({column}) FROM {table_name}").fetchone()[0])

        con.close()

        return results, int(last_rowid)


    def list_ids(self) -> Tuple[List[tuple], int]:
        con = sql.connect(self.ID_DB_NAME)
        cur = con.cursor()

        results = cur.execute("SELECT * FROM id").fetchall()

        last_rowid = int(cur.execute(f"SELECT MAX(row_id) FROM id").fetchone()[0])

        con.close()

        return results, int(last_rowid)


    def list_specific_id(self, rowid : int) -> tuple:

        con = sql.connect(self.ID_DB_NAME)
        cur = con.cursor()
        results = cur.execute(f"SELECT * FROM id WHERE row_id = ?", (rowid,)).fetchone()
        con.close()

        return results


    def delete_ids(self, rowid):
        con = sql.connect(self.ID_DB_NAME)
        cur = con.cursor()

        cur.execute("DELETE FROM id WHERE row_id = ?", (rowid,))

        con.commit()
        con.close()

    def insert_ids(self, code : str, description : str):
        con = sql.connect(self.ID_DB_NAME)
        cur = con.cursor()

        cur.execute("INSERT INTO id (code, description) VALUES (?, ?)", (code, description))

        con.commit()
        con.close()


    #def insert_materials(self):
    #    ...

    #def delete_materials(self):
    #    ...