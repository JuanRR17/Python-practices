import csv
import sys

user_input = sys.argv

if len(user_input) < 3:
    sys.exit("Too few command-line arguments")
if len(user_input) > 3:
    sys.exit("Too many command-line arguments")

try:
    students = []
    with open(user_input[1], "r") as before:
        reader = csv.DictReader(before)
        for row in reader:
            last, first = row["name"].strip('"').split(", ")
            students.append(
                {
                "first":first,
                "last": last,
                "house":row["house"]
                },
            )

    with open(user_input[2], "w") as after:
        fieldnames = ["first","last","house"]
        writer = csv.DictWriter(after, fieldnames = fieldnames)
        writer.writeheader()
        for student in students:
            writer.writerow(student)

except FileNotFoundError:
    sys.exit(f"Could not read {user_input[1]}")

else:
    sys.exit()
