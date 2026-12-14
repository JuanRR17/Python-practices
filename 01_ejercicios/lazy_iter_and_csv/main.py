import csv
import sys
from contextlib import contextmanager
# 1. Read CSV Files.
# Use context managers (`with`) when opening files.

def read_file(file):
    try:
        with open(file, "r", encoding = "utf-8") as open_file:
            reader = csv.DictReader(open_file)
            for row in reader:
                #print(row)
                yield row
    except FileNotFoundError as error:
        raise FileNotFoundError("File Not Found") from error


# 2. Sort Student Records by `student_id` with sorted().
def sort_by_id(file:str) -> list:
    sorted_list = []
    
    return sorted_list
    


# 3. Match Student Records with zip()

# 4. Calculate Final Grades

# 5. Generate the Report with enumerate()

# 6. Display a Summary

def main():
    sort_by_id("students.csv")    
if __name__ == "__main__":
    main()