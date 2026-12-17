import csv
from collections.abc import Iterator, Iterable
import os
import tempfile
import math

# 1. Read CSV Files.
# Use context managers (`with`) when opening files.

def read_file(file:str, req_fields:set[str]) -> Iterator[dict]:
    id_checker = set()
    try:
        with open(file, "r", encoding = "utf-8") as open_file:
            reader = csv.DictReader(open_file)

            if not reader.fieldnames:
                raise ValueError("CSV file is empty or has no header")
            
            if len(reader.fieldnames) != len(set(reader.fieldnames)):
                raise ValueError("Duplicated column names in CSV")

            missing_fields = req_fields - set(reader.fieldnames)

            if missing_fields:
                raise ValueError(f"Missing columns: {missing_fields}")

            has_records = False
            
            for row in reader:
                has_records = True
                for field in req_fields:
                    value = row[field]

                    if value is None or value.strip() == "":
                        raise ValueError(f"The record {row} has empty fields")
                    
                    if "score" in field:
                        validate_score(row[field])

                if row["student_id"] in id_checker:
                    raise ValueError(f"The student with Id {row['student_id']} is repeated")
                id_checker.add(row["student_id"])
                
                yield row

            if not has_records:
                raise ValueError("No records found")

    except FileNotFoundError as error:
        raise FileNotFoundError(f"File Not Found: {file}") from error

# 1.5 Validate scores
def validate_score(score:str) -> float:
    try:
        conv_score = float(score)
    except (ValueError, TypeError) as error:
        raise ValueError("Score value not valid") from error
    if not math.isfinite(conv_score):
        raise ValueError("Score value not valid")
    if not 0<= conv_score <= 100:
        raise ValueError("Score value not valid")
    return conv_score

# 2. Sort Student Records by `student_id` with sorted().
def sort_by_id(file:str, req_fields:set) -> list[dict]:
    return sorted(read_file(file, req_fields), key = lambda x:x["student_id"])

# 3. Match Student Records with zip()
def match_results(students:Iterable[dict], results:Iterable[dict]) -> Iterator[dict]:
    for student, result in zip(students, results, strict = True):
        if student["student_id"] != result["student_id"]:
            raise ValueError("Students Id don't match")

    # 4. Calculate Final Grades
        exam_score = float(result["exam_score"])
        project_score = float(result["project_score"])
        final_grade:float = exam_score*0.60 + project_score*0.40
        final_grade = round(final_grade,2)
        yield {
            "student_id":student["student_id"],
            "first_name":student["first_name"],
            "last_name":student["last_name"],
            "exam_score":result["exam_score"],
            "project_score": result["project_score"],
            "final_grade": final_grade
            }

# Assign position to students
def assign_positions(records: Iterable[dict]) -> Iterator[dict]:
    for position, student in  enumerate(records, start=1):
        student["position"] = position

        yield student

# 5. Generate the Report with enumerate()
def generate_report(records: Iterable[dict], filename: str) -> None:
    temp_route = None
    try:
        # Create temporary file
        # in order to protect the former report in case an error occurs
        # while registers are being generated 
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="",
            delete=False,
            suffix=".csv",
            # | So that the temporary file will be created in the same folder than the definitive report.
            # V
            dir=os.path.dirname(os.path.abspath(filename))
            ) as temp_file:

            temp_route = temp_file.name
            fieldnames = ["position","student_id","first_name","last_name","exam_score","project_score","final_grade"]
            writer = csv.DictWriter(temp_file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(records)
        # Temp file is now closed

        # If everything goes well, we replace the current report with the newly created report in the temporary file
        os.replace(temp_route, filename)
    except Exception:
        # If there is any Error, then remove temp file
        if temp_route and os.path.exists(temp_route):
            os.remove(temp_route)
        raise

# 6. Display a Summary
def display_report(file):
    try:
        with open(file, "r", encoding = "utf-8") as open_file:
            reader = csv.DictReader(open_file)
            total_students:int = 0
            sum_average:float = 0.0
            final_grades = []
            for row in reader:
                grade = float(row["final_grade"])
                total_students += 1
                sum_average += grade
                final_grades.append(grade)

    except FileNotFoundError as error:
        raise FileNotFoundError(f"File Not Found: {file}") from error
    
    if total_students == 0:
        raise ValueError("No records found")
    
    average_final_grade:float = round(sum_average / total_students, 2)

    final_grades.sort()
    highest_final_grade:float = max(final_grades)
    lowest_final_grade:float = min(final_grades)

    print(
        "Report generated successfully\n"
        "\n"
        f"Total students: {total_students}\n"
        f"Average final grade: {average_final_grade}\n"
        f"Highest final grade: {highest_final_grade}\n"
        f"Lowest final grade: {lowest_final_grade}\n"
        )

def main():
    students = sort_by_id(
        "students.csv",
         {"student_id", "first_name", "last_name"}
         )
    results = sort_by_id(
        "exam_results.csv",
        {"student_id", "exam_score", "project_score"}
        )
    generate_report(assign_positions(match_results(students, results)), "report.csv")
    display_report("report.csv")
        
if __name__ == "__main__":
    main()