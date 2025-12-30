import sqlite3 as sql

con = sql.connect("material.db")
cur = con.cursor()

# type
cur.execute("""
            CREATE TABLE IF NOT EXISTS product_types(
                product_type_row VARCHAR(3) NOT NULL,
                product_type_code VARCHAR(3) PRIMARY KEY,
                product_type_name VARCHAR(50) NOT NULL
            )
            """)

# template
cur.execute("""
            CREATE TABLE IF NOT EXISTS product_templates (
                product_template_row VARCHAR(3) NOT NULL,
                product_template_code VARCHAR(3) PRIMARY KEY,
                template_name VARCHAR(50) NOT NULL,
                full_template_code VARCHAR(50)
            )
            """)

# fabric
cur.execute("""
            CREATE TABLE IF NOT EXISTS product_fabrics (
                product_fabric_row VARCHAR(3) NOT NULL,
                product_fabric_code VARCHAR(3) PRIMARY KEY,
                fabric_name VARCHAR(100) NOT NULL
            )
            """)

# color
cur.execute("""
            CREATE TABLE IF NOT EXISTS product_colors (
                product_color_row VARCHAR(3) NOT NULL,
                product_color_code VARCHAR(4) PRIMARY KEY,
                color_name VARCHAR(50) NOT NULL
            )
            """)

# size
cur.execute("""
            CREATE TABLE IF NOT EXISTS product_sizes (
                product_size_row VARCHAR(3) NOT NULL,
                product_size_code VARCHAR(2) PRIMARY KEY,
                size_name VARCHAR(20) NOT NULL
            )
            """)

# customize
cur.execute("""
            CREATE TABLE IF NOT EXISTS product_customizations (
                product_customize_row VARCHAR(2) NOT NULL,
                product_customize_code CHAR(1) PRIMARY KEY,
                customize_name VARCHAR(20) NOT NULL
            )
            """)

types = [
    ("1", "SC", "Scrubs"),
    ("2", "ST", "Scrubs Top"),
    ("3", "SP", "Scrubs Pants"),
    ("4", "LC", "Lab Coat"),
    ("5", "MC", "Medical Cap"),
    ("6", "US", "Under Scrubs")
]

templates = [
    ("1", "001", "Junior", "Junior101"),
    ("2", "002", "Liberta", "Liberta002"),
    ("3", "003", "Mediflex", "mediflex003"),
    ("4", "004", "Domina", "Domina004"),
    ("5", "005", "Joy", "Joy005"),
    ("6", "006", "Bianca", "Bianca006"),
    ("7", "007", "Classic", "Classic007"),
    ("8", "008", "Women UnderScrubs", "WOMENUnderScrubs008"),
    ("9", "009", "Classic M. Cap", "ClassicCap009"),
    ("10", "010", "Mediflex M. Cap", "MediflexCap010"),
    ("11", "011", "Hijab Cap", "HijabCap011"),
    ("12", "012", "Swan", "Swan012"),
    ("13", "013", "Homa", "Homa013"),
    ("14", "014", "Men UnderScrubs", "MenUnderScrubs014")
]

fabrics = [
    ("1", "01", "Tetron"),
    ("2", "02", "Bengaline"),
    ("3", "03", "Tencel"),
    ("4", "04", "Tergal"),
    ("5", "05", "Micro Print"),
    ("6", "06", "Printed Linen"),
    ("7", "07", "Sports Jersey")
]

colors = [
    ("1", "BK1", "Black"),
    ("2", "BL1", "Sky Blue"),
    ("3", "BL2", "Blue Grey"),
    ("4", "BL3", "Light Carbon Blue"),
    ("5", "BL4", "Carbon Blue"),
    ("6", "BL5", "Dark Blue"),
    ("7", "GY1", "Grey"),
    ("8", "RD1", "Red"),
    ("9", "MN1", "Maroon"),
    ("10", "GR1", "Light Green"),
    ("11", "GR2", "Pistachio Green"),
    ("12", "GR3", "Teal Green"),
    ("13", "GR4", "Mustard Green"),
    ("14", "GR5", "Dark Olive Green"),
    ("15", "PL1", "Purple"),
    ("16", "PL2", "Eggplant Purple"),
    ("17", "PK1", "Pink"),
    ("18", "PK2", "Nude Pink"),
    ("19", "NY1", "Navy Blue"),
    ("20", "NY2", "Light Navy Blue"),
    ("21", "NY3", "Dark Navy Blue"),
    ("22", "MV1", "Mustard Yellow"),
    ("23", "WT1", "White")
]

sizes = [
    ("1", "01", "XXS"),
    ("2", "02", "XS"),
    ("3", "03", "S"),
    ("4", "04", "M"),
    ("5", "05", "L"),
    ("6", "06", "XL"),
    ("7", "07", "XXL"),
    ("8", "08", "XXXL"),
    ("9", "34", "34"),
    ("10", "36", "36"),
    ("11", "38", "38"),
    ("12", "40", "40"),
    ("13", "42", "42"),
    ("14", "44", "44"),
    ("15", "46", "46"),
    ("16", "48", "48"),
    ("17", "50", "50"),
    ("18", "52", "52"),
    ("19", "54", "54"),
    ("20", "FS", "Free Size")
]

customizations = [
    ("1", "R", "REGULAR"),
    ("2", "J", "JOGGER")
]

# adding the content
cur.executemany("INSERT OR IGNORE INTO product_types VALUES(?, ?, ?)", types)
cur.executemany("INSERT OR IGNORE INTO product_templates VALUES(?, ?, ?, ?)", templates)
cur.executemany("INSERT OR IGNORE INTO product_fabrics VALUES(?, ?, ?)", fabrics)
cur.executemany("INSERT OR IGNORE INTO product_colors VALUES(?, ?, ?)", colors)
cur.executemany("INSERT OR IGNORE INTO product_sizes VALUES(?, ?, ?)", sizes)
cur.executemany("INSERT OR IGNORE INTO product_customizations VALUES(?, ?, ?)", customizations)
con.commit()

res = cur.execute("SELECT * FROM product_templates").fetchall()
a, b, c, d = res[0]

print(a, b, c, d, sep='\n')

con.close()
