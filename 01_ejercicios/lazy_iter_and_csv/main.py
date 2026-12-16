import csv
from collections.abc import Iterator, Iterable
import os
import tempfile

# 1. Read CSV Files.
# Use context managers (`with`) when opening files.

def read_file(file:str) -> Iterator[dict]:
    id_checker = set()
    try:
        with open(file, "r", encoding = "utf-8") as open_file:
            reader = csv.DictReader(open_file)

            if not reader.fieldnames:
                raise ValueError("CSV file is empty or has no header.")
            if len(reader.fieldnames) != len(set(reader.fieldnames)):
                raise ValueError("Duplicated column names in CSV.")

            required_fields = {"student_id", "first_name", "last_name"}

            missing_fields = required_fields - set(reader.fieldnames)

            if missing_fields:
                raise ValueError(f"Missing columns: {missing_fields}")
            for row in reader:
                for field in required_fields:
                    value = row[field]
                    if value is None or value.strip() == "":
                        raise ValueError(f"The student {row} has empty fields.")
                if row["student_id"] in id_checker:
                    raise ValueError("Student Id is repeated.")
                id_checker.add(row["student_id"])
                yield row
    except FileNotFoundError as error:
        raise FileNotFoundError(f"File Not Found: {file}") from error


# 2. Sort Student Records by `student_id` with sorted().
def sort_by_id(file:str) -> list:
    return sorted(read_file(file), key = lambda x:x["student_id"])

# 3. Match Student Records with zip()
def match_results(students:Iterable[dict], results:Iterable[dict]) -> Iterator[dict]:
    for student, result in zip(students, results, strict = True):
        if student["student_id"] != result["student_id"]:
            raise ValueError("Students Id don't match.")

    # 4. Calculate Final Grades
        final_grade:float = float(result["exam_score"])*0.60 + float(result["project_score"])*0.40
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
        #Create temporary file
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
        if temp_route:
            os.remove(temp_route)
        raise

# 6. Display a Summary

def main():
    students = sort_by_id("students.csv")
    results = sort_by_id("exam_results.csv")
    generate_report(assign_positions(match_results(students, results)), "report.csv")

        
if __name__ == "__main__":
    main()