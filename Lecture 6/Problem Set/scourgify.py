import sys
import csv


# check errors
if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

original_file = sys.argv[1]
edited_file = sys.argv[2]

if not original_file.endswith('.csv'):
    sys.exit("Not a CSV file")


# main program
students = []

try:
    with open(original_file) as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append({'name': row['name'], 'house': row['house']})
except FileNotFoundError:
   sys.exit(f"Could not read {original_file}")

for i in students:
    last_name, first_name= i['name'].split(', ')
    del i['name']
    i['first'] = first_name
    i['last'] = last_name

with open(edited_file, 'w') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=['first', 'last', 'house'])
    writer.writeheader()
    for row in students:
        writer.writerow(row)
