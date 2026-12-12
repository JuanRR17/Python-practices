import csv
import sys

from tabulate import tabulate

if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")

if len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

input_file = sys.argv[1]

try:
    if input_file.split(".")[1] != "csv":
        sys.exit("Not a CSV file")
except IndexError:
    sys.exit("Not a CSV file")

try:
    with open(input_file,"r") as file:
        reader = csv.DictReader(file)
        headers =  reader.fieldnames
        table = []

        for row in reader:
            table_row = []
            for key, values in row.items():
                table_row.append(values)
            table.append(table_row)

except FileNotFoundError:
    sys.exit("File does not exist")

else:
    print(tabulate(table, headers, tablefmt="grid"))
