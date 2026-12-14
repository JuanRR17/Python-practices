# Course Results Auditor

## 1. Project Overview

Develop a command-line application called **Course Results Auditor**.

The application must read student information and exam results from two separate CSV files, match the records, calculate the final grades, and generate a CSV report.

The main purpose of this project is to practise Python iteration techniques, lazy evaluation, sorting, and CSV file handling.

You must use the following Python features:

- `zip()`
- `sorted()`
- `enumerate()`
- `csv.DictReader`
- `csv.DictWriter`

You must understand the role of each feature and use it appropriately.

---

## 2. Input Files

The application receives two CSV files.

### File 1: students.csv

Contains basic student information.

```csv
student_id,first_name,last_name
103,Alice,Johnson
101,John,Smith
104,Emma,Brown
102,David,Wilson
```

### File 2: exam_results.csv

Contains the exam results for each student.

```csv
student_id,exam_score,project_score
102,75,85
104,90,95
101,80,70
103,65,75
```

**Important:** The records in both files are not necessarily in the same order.

---

## 3. Application Requirements

### Requirement 1: Read CSV Files

The application must:

1. Open both CSV files.
2. Use `csv.DictReader` to read their contents.
3. Avoid using `csv.reader`.
4. Access the CSV fields using their column names.

### Requirement 2: Sort Student Records

The application must:

1. Sort student records by `student_id`.
2. Sort exam records by `student_id`.
3. Use the built-in `sorted()` function.
4. Ensure that both collections are ordered consistently before matching them.

### Requirement 3: Match Student Records

The application must:

1. Use `zip()` to iterate over the two sorted collections simultaneously.
2. Match each student with their corresponding exam results.
3. Avoid accessing records using manually maintained indexes.
4. Avoid creating unnecessary intermediate collections.

### Requirement 4: Calculate Final Grades

For each student, calculate the final grade using this formula:

- Exam score: 60% of the final grade.
- Project score: 40% of the final grade.

Formula:

`final_grade = exam_score * 0.60 + project_score * 0.40`

The final grade must be rounded to two decimal places.

### Requirement 5: Generate the Report

The application must:

1. Use `enumerate()` to assign a sequential position to every student in the final report.
2. Start numbering at 1.
3. Use `csv.DictWriter` to generate the output CSV file.
4. Write the following columns:
   - position
   - student_id
   - first_name
   - last_name
   - exam_score
   - project_score
   - final_grade

The generated file must be called `final_report.csv`.

### Requirement 6: Display a Summary

After generating the report, display:

- Total number of students processed.
- Highest final grade.
- Lowest final grade.
- Average final grade.

---

## 4. Data Validation and Error Handling

The application must handle the following situations:

1. One or both input files do not exist.
2. An input file is empty or contains missing columns.
3. A student ID appears more than once in either file.
4. A student has no corresponding exam record.
5. An exam record has no corresponding student.
6. A score contains invalid data.
7. A score is outside the valid range (0–100).

The application must not silently ignore invalid or inconsistent records.

If the input data cannot be processed reliably, the application must report the problem clearly and avoid generating an apparently valid but incomplete report.

---

## 5. Rules and Restrictions

### You MUST:

- Use `csv.DictReader` for reading CSV files.
- Use `csv.DictWriter` for writing the report.
- Use `sorted()` to sort both datasets.
- Use `zip()` to match sorted records.
- Use `enumerate()` to number report entries.
- Use context managers (`with`) when opening files.
- Use functions to separate the different responsibilities of the application.
- Use meaningful variable and function names.
- Follow PEP 8 conventions.

### You MUST NOT:

- Use pandas or NumPy.
- Use `csv.reader`.
- Use `csv.writer`.
- Use manually maintained indexes to match records.
- Use nested loops to match students and exam records.
- Use `readlines()` to load the CSV files.
- Use global variables to share application data.
- Hardcode the student records in the application.
- Generate the final report if the input data contains inconsistencies.

---

## 6. Expected Output

After processing the example files, `final_report.csv` should contain:

```csv
position,student_id,first_name,last_name,exam_score,project_score,final_grade
1,101,John,Smith,80,70,76.00
2,102,David,Wilson,75,85,79.00
3,103,Alice,Johnson,65,75,69.00
4,104,Emma,Brown,90,95,92.00
```

The terminal summary should display something similar to:

```text
COURSE RESULTS SUMMARY
----------------------
Students processed: 4
Highest final grade: 92.00
Lowest final grade: 69.00
Average final grade: 79.00

Report generated successfully: final_report.csv
```

---

## 7. Project Structure

Organise your project using the following structure:

```text
course_results_auditor/
│
├── main.py
├── students.csv
├── exam_results.csv
├── final_report.csv
│
└── README.md
```

You are free to create additional Python modules if you consider it necessary.

---

## 8. Learning Objectives

By completing this project, you should be able to:

1. Understand how lazy iterators work.
2. Distinguish between lazy iteration and eager evaluation.
3. Understand how `zip()` processes multiple iterables.
4. Understand how `enumerate()` generates indexes lazily.
5. Understand why `sorted()` returns a new list.
6. Work with dictionaries generated by `csv.DictReader`.
7. Generate structured CSV files using `csv.DictWriter`.
8. Design a small application with separate responsibilities.
9. Handle invalid input data safely.

**Do not try to solve everything at once. Build the application incrementally and test each component before moving to the next one.**
