import csv
from os import path
from datetime import datetime

TAX_RATE = 0.06
STORE_NAME = "Grocery Galaxy"

def read_dictionary(filename, key_column_index):    
    s_products = {}
    with open(filename, "rt", newline="") as csvfile:
        csvreader = csv.reader(csvfile, delimiter=",")
        next(csvreader)
        for row in csvreader:
            key_value = row[key_column_index].strip()
            name = row[1].strip()
            price = float(row[2])            
            s_products[key_value] = [name, price]
    return s_products

def main():
    try:
        products = read_dictionary("products.csv", key_column_index=0)
        filename = path.join(path.dirname(__file__), "products.csv")
        products_dict = read_dictionary(filename, 0)
        subtotal = 0.0
        total_items = 0

        print("All Products")
        print(products_dict)

        print("=" * 50)
        print(f"{STORE_NAME:^50}")
        print(f"{'Customer Receipt':^50}")
        print("=" * 50)
        print("Item                                 Qty   Price")

        with open("request.csv", "r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                product_number = row[0].strip()
                quantity = int(row[1])

                product = products[product_number]
                name = product[0]
                price = float(product[1])

                line_total = quantity * price
                subtotal += line_total
                total_items += quantity

                print(f"{name:<32} {quantity:>6}  ${price:>7.2f}")

        tax = round(subtotal * TAX_RATE, 2)
        total = round(subtotal + tax, 2)

        print("-" * 50)
        print(f"Number of items:          {total_items:>10}")
        print(f"Subtotal:                 ${subtotal:>10.2f}")
        print(f"Sales tax (6%):           ${tax:>10.2f}")
        print(f"TOTAL:                    ${total:>10.2f}")
        print("-" * 50)
        print("Thank you for shopping with us!")

        now = datetime.now()
        print(f"Date/Time: {now:%Y-%m-%d %H:%M:%S}")

    except FileNotFoundError as err:
        print(f"[Error] File not found: {err.filename}")
    except PermissionError as err:
        print(f"[Error] Permission denied when opening: {err.filename}")
    except KeyError as err:
        print(f"[Error] Product code not found in request.csv: {err.args[0]}")
    else:
       print("Receipt generated successfully.")
    finally:
        print("Program finished.")


if __name__ == "__main__":
    main()