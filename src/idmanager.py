from barcode import Code39
from barcode.writer import ImageWriter
from dbmanager import DBManager
import os


class IDManager:
    def __init__(self, description, code):
        self.description : str = description
        self.code : str = code


    def init_id(self):
        print("Creating a new ID")

        print("Choosing the product's type\n")
        results = DBManager().list_materials("product_types")
        for row in results:
            print(f"{row[0]}. {row[2]}")

        # choosing the type
        while True:
            try:
                rowid = int(input("Enter a row id: "))
                results, last_rowid = DBManager().list_specific_material("product_types", "product_type_row", rowid)
                if not(1 <= rowid <= last_rowid):
                    raise ValueError

                self.code += results[1]
                self.description += results[2] + " "

                if os.name == "nt":
                    os.system("cls")
                else:
                    os.system("clear")

                break
            except(ValueError, TypeError):
                print(f"Please enter a number in the current range\n")


        print("Choosing the product's template\n")
        results = DBManager().list_materials("product_templates")

        for row in results:
            print(f"{row[0]}. {row[2]} | {row[3]}")

        while True:
            try:
                rowid = int(input("Enter a row id: "))
                results, last_rowid = DBManager().list_specific_material("product_templates", "product_template_row", rowid)
                if not(1 <= rowid <= last_rowid):
                    raise ValueError

                self.code += results[1]
                self.description += results[2]

                if os.name == "nt":
                    os.system("cls")
                else:
                    os.system("clear")

                break
            except(ValueError, TypeError):
                print(f"Please enter a number in the current range\n")


        print("Choosing the product's fabric\n")
        results = DBManager().list_materials("product_fabrics")
        for row in results:
            print(f"{row[0]}. {row[2]}")

        while True:
            try:
                rowid = int(input("Enter a row id: "))
                results, last_rowid = DBManager().list_specific_material("product_fabrics", "product_fabric_row", rowid)
                if not(1 <= rowid <= last_rowid):
                    raise ValueError

                self.code += results[1]
                self.description += results[2]

                if os.name == "nt":
                    os.system("cls")
                else:
                    os.system("clear")

                break
            except (ValueError, TypeError):
                print(f"Please enter a number in the current range\n")


        print("Choosing the product's color\n")
        results = DBManager().list_materials("product_colors")

        for row in results:
            print(f"{row[0]}. {row[2]}")

        while True:
            try:
                rowid = int(input("Enter a row id: "))
                results, last_rowid = DBManager().list_specific_material("product_colors", "product_color_row", rowid)
                if not (1 <= rowid <= last_rowid):
                    raise ValueError

                self.code += results[1]
                self.description += results[2]

                if os.name == "nt":
                    os.system("cls")
                else:
                    os.system("clear")

                break
            except (ValueError, TypeError):
                print(f"Please enter a number in the current range\n")


        print("Choosing the product's size\n")
        results = DBManager().list_materials("product_sizes")

        for row in results:
            print(f"{row[0]}. {row[2]}")

        while True:
            try:
                rowid = int(input("Enter a row id: "))
                results, last_rowid = DBManager().list_specific_material("product_sizes", "product_size_row", rowid)
                if not (1 <= rowid <= last_rowid):
                    raise ValueError

                self.code += results[1]
                self.description += results[2]

                if os.name == "nt":
                    os.system("cls")
                else:
                    os.system("clear")

                break
            except (ValueError, TypeError):
                print(f"Please enter a number in the current range\n")


        print("Adding customization\n")
        results = DBManager().list_materials("product_customizations")

        for row in results:
            print(f"{row[0]}. {row[2]}")

        while True:
            try:

                rowid = int(input("Enter a row id(PRESS 0 TO SKIP):"))

                if rowid == 0:
                    if os.name == "nt":
                        os.system("cls")
                    else:
                        os.system("clear")
                    break
                elif not(1<= rowid <= last_rowid):
                    raise ValueError

                results, last_rowid = DBManager().list_specific_material("product_customizations", "product_customize_row", rowid)

                self.code += results[1]
                self.description += results[2]

                if os.name == "nt":
                    os.system("cls")
                else:
                    os.system("clear")

                break
            except (ValueError, TypeError):
                print(f"Please enter a number in the current range\n")

        if os.name == "nt":
            os.system("cls")
        else:
            os.system("clear")

        DBManager().insert_ids(self.description, self.code)

        while True:
            try:
                choice = str(input("Do you want to create a barcode? (y/n): ")).strip().lower()
                if choice not in ["y", "n"]:
                    raise ValueError
                elif choice == "y":
                    Code39(self.code).save("new_barcode")
                    break
            except ValueError:
                print("Try again")

            if os.name == "nt":
                os.system("cls")
            else:
                os.system("clear")


    def delete_id(self):
        id_results, last_rowid = DBManager().list_ids()

        for idx, row in enumerate(id_results, start=1):
            print(f"{idx}. {row[2]}")

        while True:
            try:
                choice = int(input("Enter a row number to be deleted: "))
                if not(1 <= choice <= last_rowid):
                    raise ValueError

                real_id = id_results[choice - 1][0]

                DBManager().delete_ids(real_id)

                print("Deleted Successfully")

                break
            except ValueError:
                print("Enter a number! Try again.")


    def print_old_id(self):
        id_results, last_rowid = DBManager().list_ids()

        for idx, row in enumerate(id_results, start=1):
            print(f"{idx}. {row[2]}")

        while True:
            try:
                choice = int(input("Enter a row number: "))

                if not(1 <= choice <= last_rowid):
                    raise ValueError

                real_id = id_results[choice - 1][0]

                result = DBManager().list_specific_id(real_id)

                self.code = result[1]
                self.description = result[2]

                Code39(self.code).save("new_barcode")

                print(f"{self.description} printed successfully!")

                break
            except ValueError:
                print("Enter a number in the current range\n")
