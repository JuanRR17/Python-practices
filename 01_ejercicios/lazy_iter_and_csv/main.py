import csv
import sys
from contextlib import contextmanager
from collections.abc import Iterator
# 1. Read CSV Files.
# Use context managers (`with`) when opening files.

def read_file(file:str) -> Iterator[dict]:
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
    sorted_by_id = sorted(read_file(file), key = lambda x:x["student_id"])
    return sorted_by_id

# 3. Match Student Records with zip()
def match_results(students:list, results:list) -> list:
    register:list = []
    for student, result in zip(students, results, strict = True):
        if student["student_id"] != result["student_id"]:
            raise ValueError("Student Ids don't match.")

        final_grade:float = result["exam_score"]*0.60 + result["project_score"]*0.40
        final_grade = round(final_grade,2)
        register.append(
            {
            "position":0,
            "student_id":student["student_id"],
            "first_name":student["first_name"],
            "last_name":student["last_name"],
            "exam_score":result["exam_score"],
            "project_score": result["project_score"],
            "final_grade": final_grade
            }
            )
    return register

# 4. Calculate Final Grades

# 5. Generate the Report with enumerate()

# 6. Display a Summary

def main():
    students = sort_by_id("students.csv")
    results = sort_by_id("exam_results.csv")
    records = match_results(students, results)

    for record in records:
        print(record)
        
if __name__ == "__main__":
    main()