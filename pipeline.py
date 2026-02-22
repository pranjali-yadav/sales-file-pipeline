import csv

## Reads CSV File

input_file = "sales_raw.csv"

with open(input_file, "r") as file:
    reader = csv.DictReader(file)
    data = list(reader) 


## Separates good vs bad records (very common DE task)

clean_data = []
error_data = []

for row in data:
    try:
        if not row["quantity"] or not row["price"] or not row["city"]:
            raise ValueError("Missing value")

        quantity = int(row["quantity"])
        price = float(row["price"])

        row["quantity"] = quantity
        row["price"] = price

        clean_data.append(row)

    except:
        error_data.append(row)

print("Clean:", clean_data)
print("Error:", error_data)

## Add new column 'Revenue'

for row in clean_data:
    row["revenue"] = row["quantity"] * row["price"]

## Write Clean Data File

output_file = "sales_clean.csv"

with open(output_file, "w", newline="") as file:
    fieldnames = ["order_id","product","quantity","price","city","revenue"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(clean_data)

## Write Error File

with open("sales_error.csv", "w", newline="") as file:
    fieldnames = ["order_id","product","quantity","price","city"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(error_data)

## Generate Summary Report

total_orders = len(clean_data)
total_revenue = sum(row["revenue"] for row in clean_data)

city_revenue = {}

for row in clean_data:
    city = row["city"]
    city_revenue[city] = city_revenue.get(city, 0) + row["revenue"]

with open("sales_report.txt", "w") as file:
    file.write(f"Total Orders: {total_orders}\n")
    file.write(f"Total Revenue: {total_revenue}\n")
    file.write("City Revenue:\n")

    for city, rev in city_revenue.items():
        file.write(f"{city}: {rev}\n")