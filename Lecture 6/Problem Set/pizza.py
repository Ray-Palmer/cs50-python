import sys
import csv
from tabulate import tabulate

# check errors
if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

name_of_file = sys.argv[1]

if not name_of_file.endswith('.csv'):
    sys.exit("Not a CSV file")


# main program
table = []

try:
    with open(name_of_file) as file:
        reader = csv.reader(file)
        for row in reader:
            table.append(row)
except FileNotFoundError:
   sys.exit("File does not exist")

print(tabulate(table[1:], headers=table[0], tablefmt="grid"))
