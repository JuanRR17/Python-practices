import pytest
import csv
from main import generate_report
from main import read_file
from main import validate_score
from main import match_results
from main import assign_positions
from main import sort_by_id
from main import display_report
from main import main

# Test that the report is created successfully
def test_generate_report_success(tmp_path):
    # Arrange: create an old report
    # tmp_path is a temporary folder by pytest
    report = tmp_path / "report.csv"
    report.write_text("INFORME ANTIGUO", encoding="utf-8")

    # Act: generate a new report
    records = [
        {
            "position": 1,
            "student_id": "101",
            "first_name": "John",
            "last_name": "Smith",
            "exam_score": "80",
            "project_score": "70",
            "final_grade": 76.0
        }
    ]

    generate_report(records, str(report))

    # Assert: check the new report
    content = report.read_text(encoding="utf-8")
    assert "INFORME ANTIGUO" not in content
    assert "John" in content

# Test that if there is an error, the original record.csv remains intact
def broken_records():
    yield {
        "position": 1,
        "student_id": "101",
        "first_name": "John",
        "last_name": "Smith",
        "exam_score": "80",
        "project_score": "70",
        "final_grade": 76.0
    }

    raise ValueError("Simulated error")

def test_generate_report_error(tmp_path):
    # Arrange
    report = tmp_path / "report.csv"
    report.write_text("INFORME ANTIGUO", encoding="utf-8")

    # The generator raises a ValueError
    records = broken_records()

    # Act & Assert
    # pytest tool that tests if during the execution of a code block the indicated exception is raised
    # "with" because "pytest.raises" works like a context manager
    with pytest.raises(ValueError):    # means "I expect the code that I'm going to execute raises a ValueError"
        # The code within the "with" is the code whose exception we want to check
        generate_report(records, str(report))
    # When an expected Error is found, "with" exits the block, so we need to do them separately for other inputs,
    # or to use @pytest.mark.parametrize


    # Assert
    content = report.read_text(encoding="utf-8")
    assert content == "INFORME ANTIGUO"
    # v Returns a list with the files and folders inside tmp_path
    # == 1 because the original report = tmp_path / "report.csv" should still be there
    assert len(list(tmp_path.iterdir())) == 1

# Test that if a CSV has duplicated IDs an error will be raised
def test_read_file_duplicates(tmp_path):
    #Arrange
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "student_id,first_name,last_name\n"
        "101,John,Smith\n"
        "102,Alice,Johnson\n"
        "101,Peter,Brown\n",
        encoding="utf-8"
    )

    #Act & Assert
    with pytest.raises(ValueError, match = "The student with Id 101 is repeated"):
        # Because "read_file" yields an iterator, we need to consume it with a list() 
        list(read_file(str(csv_file), {"student_id", "first_name", "last_name"}))

# Test that if a CSV has not duplicated IDs it will return a list
def test_read_file_without_duplicates(tmp_path):
    #Arrange
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "student_id,first_name,last_name\n"
        "103,John,Smith\n"
        "102,Alice,Johnson\n"
        "101,Peter,Brown\n",
        encoding="utf-8"
    )

    # Act and Assert
    output = list(read_file(str(csv_file), {"student_id", "first_name", "last_name"}))
    assert output[0]["student_id"] == "103"
    assert output[1]["student_id"] == "102"
    assert output[2]["student_id"] == "101"
    
# Test that if a student lacks a field it will return an exception
def test_read_file_missing_field(tmp_path):
    #Arrange
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "student_id,first_name,last_name\n"
        "101,John,Smith\n"
        "102,Alice\n",
        encoding="utf-8"
    )

    #Act and Assert
    with pytest.raises(ValueError, match = r"The record .*'student_id': '102', 'first_name': 'Alice', 'last_name': None.* has empty fields"):
        # Because "read_file" yields an iterator, we need to consume it with a list() 
        list(read_file(str(csv_file), {"student_id", "first_name", "last_name"}))

# Test empty csv
def test_read_file_empty_csv(tmp_path):
    #Arrange
    csv_file = tmp_path / "students.csv"
    csv_file.write_text("")

    #Act and Assert
    with pytest.raises(ValueError, match = "CSV file is empty or has no header"):
        # Because "read_file" yields an iterator, we need to consume it with a list()
        list(read_file(str(csv_file), {"student_id", "first_name", "last_name"}))

# Test missing columns
def test_read_file_missing_columns(tmp_path):
    #Arrange
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "student_id,first_name",
        encoding="utf-8"        
        )

    #Act and Assert
    with pytest.raises(ValueError, match = r"Missing columns:.*last_name.*"):
        # Because "read_file" yields an iterator, we need to consume it with a list()
        list(read_file(str(csv_file), {"student_id", "first_name", "last_name"}))

#Test no records
def test_read_file_header_without_records(tmp_path):
    #Arrange
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "student_id,first_name,last_name\n",
        encoding = "utf-8"
    )

    #Act and Assert
    with pytest.raises(ValueError, match = "No records found"):
        # Because "read_file" yields an iterator, we need to consume it with a list()
        list(read_file(str(csv_file), {"student_id", "first_name", "last_name"}))

# Test duplicated columns
def test_read_file_duplicate_columns(tmp_path):
    #Arrange
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "student_id,first_name,last_name,student_id\n"
        "101,John,Smith\n"
        "102,Alice,Johnson\n",
        encoding="utf-8"
    )

    with pytest.raises(ValueError, match = "Duplicated column names in CSV"):
        # Because "read_file" yields an iterator, we need to consume it with a list()
        list(read_file(str(csv_file), {"student_id", "first_name", "last_name"}))

# Test csv with optional empty field is valid
def test_read_file_optional_empty_field(tmp_path):
        #Arrange
        csv_file = tmp_path / "students.csv"
        csv_file.write_text(
            "student_id,first_name,last_name,email\n"
            "101,John,Smith\n"
            "102,Alice,Johnson\n",
            encoding="utf-8"
        )

        #Assert
        # Because "read_file" yields an iterator, we need to consume it with a list()
        output = list(read_file(str(csv_file), {"student_id", "first_name", "last_name"}))
        assert output[0]["first_name"] == "John"
        assert output[1]["first_name"] == "Alice"

#Test with exam_results.csv data
def test_read_file_exam_results_valid(tmp_path):
    #Assert
    csv_file = tmp_path / "exam_results.csv"
    csv_file.write_text(
        "student_id,exam_score,project_score\n"
        "102,75,85\n"
        "104,90,95\n",
        encoding = "utf-8"
    )

    #Assert
    # Because "read_file" yields an iterator, we need to consume it with a list()
    output = list(read_file(str(csv_file), {"student_id", "exam_score", "project_score"}))
    assert output[0]["exam_score"] == "75"
    assert output[1]["exam_score"] == "90"
    
# Test missing columns with exam results
def test_read_file_exam_results_missing_columns(tmp_path):
    #Arrange
    csv_file = tmp_path / "exam_results.csv"
    csv_file.write_text(
        "student_id,project_score",
        encoding = "utf-8"        
        )

    #Act and Assert
    with pytest.raises(ValueError, match = r"Missing columns:.*exam_score.*"):
        # Because "read_file" yields an iterator, we need to consume it with a list()
        list(read_file(str(csv_file), {"student_id", "exam_score", "project_score"}))

# Test empy project_score in exam_results.csv
def test_read_file_exam_results_empty_field(tmp_path):
    #Arrange
    csv_file = tmp_path / "exam_results.csv"
    csv_file.write_text(
        "student_id,exam_score,project_score\n"
        "102,75,85\n"
        "104,90\n",
        encoding = "utf-8"
    )

    # Act and Assert
    with pytest.raises(ValueError, match = r"The record .*'student_id': '104', 'exam_score': '90', 'project_score': None.* has empty fields"):
        # Because "read_file" yields an iterator, we need to consume it with a list()
        list(read_file(str(csv_file), {"student_id", "exam_score", "project_score"}))

# Test scores validation
# Test scores not valid raise error
@pytest.mark.parametrize("score",["abc","","nan","inf","-inf","-1","101"])
def test_score_validation_not_valid(score):

    with pytest.raises(ValueError, match = "Score value not valid"):
        validate_score(score)

# Test valid scores
@pytest.mark.parametrize("score, expected",[
    ("85",85.0),
    ("75.5",75.5),
    ("0",0.0),
    ("100",100.0),
    ("50.5",50.5)
    ])
def test_score_validation_valid_values(score,expected):
    assert validate_score(score) == expected

# Test invalid score inputs in read_file()
@pytest.mark.parametrize("score", ["abc", "nan", "-1", "101"])
# "score" must match the name of the argument of the test function
# and score will have the values on the list
# @pytest.mark.parametrize calls automatically the function below once per value in the list
def test_read_file_invalid_score_inputs(tmp_path, score):
    # Arrange
    csv_file = tmp_path / "exam_scores.csv"
    csv_file.write_text(
        "student_id,exam_score,project_score\n"
        f"102,{score},85\n",
        encoding = "utf-8"
    )

    # Act and Assert
    with pytest.raises(ValueError, match = "Score value not valid"):
        # Because "read_file" yields an iterator, we need to consume it with a list()
        list(read_file(
            str(csv_file),
            {"student_id","exam_score","project_score"}
            ))

# Test valid score inputs in read_file()
@pytest.mark.parametrize("score", ["0", "100", "50.5"])
def test_read_file_valid_score_inputs(tmp_path, score):
    # Arrange
    csv_file = tmp_path / "exam_scores.csv"
    csv_file.write_text(
        "student_id,exam_score,project_score\n"
        f"102,{score},85\n",
        encoding = "utf-8"
    )

    # Assert
    # Because "read_file" yields an iterator, we need to consume it with a list()
    output = list(read_file(str(csv_file), {"student_id","exam_score","project_score"}))

    assert output[0]["exam_score"] == score
    assert output[0]["project_score"] == "85"

# Test match_results() calculates final note correctly
def test_match_results_calculates_correctly():
    # Arrange
    students = [{
        "student_id":"102",
        "first_name":"David",
        "last_name":"Wilson"
        }]
    exam_scores = [{
        "student_id":"102",
        "exam_score":"75",
        "project_score":"85"
        }]

    # Assert
    # Because "match_results" yields an iterator, we need to consume it with a list()
    output = list(match_results(students,exam_scores))
    assert output[0]["final_grade"] == 79.0

# Test match_results() raises error if IDs don't match
def test_match_results_ids_not_matching():
    # Arrange
    students = [{
        "student_id":"102",
        "first_name":"David",
        "last_name":"Wilson"
        }]
    exam_scores = [{
        "student_id":"103",
        "exam_score":"75",
        "project_score":"85"
        }]

    # Act and Assert
    with pytest.raises(ValueError, match = "Students Id don't match"):
        # Because "match_results" yields an iterator, we need to consume it with a list()
        list(match_results(students,exam_scores))

# Test match_results() raises error if lists have different lengths
@pytest.mark.parametrize(
    "students, exam_scores",
    [
        # Case 1: more students than scores
        (
            [
                {"student_id": "102", "first_name": "David", "last_name": "Wilson"},
                {"student_id": "103", "first_name": "Alice", "last_name": "Johnson"}
            ],
            [
                {"student_id": "102", "exam_score": "75", "project_score": "85"}
            ]
        ),
        # Case 2: more scores than students
        (
            [
                {"student_id": "102", "first_name": "David", "last_name": "Wilson"}
            ],
            [
                {"student_id": "102", "exam_score": "75", "project_score": "85"},
                {"student_id": "103", "exam_score": "65", "project_score": "75"}
            ]
        )
    ]
)
def test_match_results_lists_length_not_matching(students, exam_scores):
    # Act and Assert
    with pytest.raises(ValueError):
        # Because "match_results" yields an iterator, we need to consume it with a list()
        list(match_results(students,exam_scores))

# Test assign_position()
def test_assign_position():
    # Arrange
    record = [
        {"student_id":101,"first_name":"John","last_name":"Smith","exam_score":80,"project_score": 70,"final_grade": 76.0},
        {"student_id":102,"first_name":"David","last_name":"Wilson","exam_score":75,"project_score": 85,"final_grade": 79.0},
        {"student_id":103,"first_name":"Alice","last_name":"Johnson","exam_score":65,"project_score": 75,"final_grade": 69.0},
            ]

    #Assert
    output = list(assign_positions(record))
    assert output[0]["position"] == 1
    assert output[1]["position"] == output[0]["position"] + 1
    assert output[2]["position"] == 3
    assert output[0]["first_name"] == "John"

# Test sort_by_id()
def test_sort_by_id(tmp_path):
    # Arrange
    csv_file = tmp_path / "students.csv"
    csv_file.write_text(
        "student_id,first_name,last_name\n"
        "103,Alice,Johnson\n"
        "101,John,Smith\n"
        "104,Emma,Brown\n"
        "102,David,Wilson\n"
    )
    fieldnames = {"student_id", "first_name", "last_name"}

    # Assert
    output = sort_by_id(csv_file,fieldnames)
    ids_sorted = [student["student_id"] for student in output]
    assert ids_sorted == ["101","102","103","104"]

# Test display_report()
# capsys in argument to capture what is printed in the terminal
# Test with valid input
def test_display_report_valid(tmp_path, capsys):
    # Arrange
    csv_file = tmp_path / "report.csv"
    csv_file.write_text(
        "position,student_id,first_name,last_name,exam_score,project_score,final_grade\n"
        "1,101,John,Smith,80,70,76.0\n"
        "2,102,David,Wilson,75,85,79.0\n"
        "3,103,Alice,Johnson,65,75,69.0\n"
        "4,104,Emma,Brown,90,95,92.0\n"
    )
    
    # Call to the function
    display_report(csv_file)

    # Capture the output printed out in the terminal by main()
    captured = capsys.readouterr()

    # Assert if the output matches with what it should match
    assert "Total students: 4" in captured.out
    assert "Average final grade: 79.0" in captured.out
    assert "Highest final grade: 92.0" in captured.out
    assert "Lowest final grade: 69.0" in captured.out

# Test file not found
def test_display_report_file_not_found():
    # Act and Assert
    with pytest.raises(FileNotFoundError, match = "File Not Found: rert.csv"):
        display_report("rert.csv")

# Test with headers and without registers
def test_display_report_with_headers_only(tmp_path):
    csv_file = tmp_path / "report.csv"
    csv_file.write_text(
        "position,student_id,first_name,last_name,exam_score,project_score,final_grade",
        encoding="utf-8"
    )
    with pytest.raises(ValueError, match = "No records found"):
        display_report(csv_file)

# Test main()
# Test that the report.csv file is created
def test_main(tmp_path, monkeypatch, capsys):
    # Arrange
    # | this changes the Python working directory to the temp directory provided by Python
    # | so that main() looks for files in the temp directory, not in the project directory
    # V When the test is done, pytest restores automatically the previous working directory
    monkeypatch.chdir(tmp_path)

    students_file = tmp_path / "students.csv"
    students_file.write_text(
        "student_id,first_name,last_name\n"
        "102,David,Wilson\n"
        "101,John,Smith\n",
        encoding = "utf-8"
    )

    results_file = tmp_path / "exam_results.csv"
    results_file.write_text(
        "student_id,exam_score,project_score\n"
        "101,80,70\n"
        "102,75,85\n",
        encoding = "utf-8"
    )

    # Act
    main()
    report = tmp_path / "report.csv"

    with open(report,"r") as report_csv:
        report_file = list(csv.DictReader(report_csv))

    captured = capsys.readouterr()
        
    # Assert
    assert report.exists()
    assert report_file[0]["first_name"] == "John"
    assert report_file[1]["first_name"] == "David"
    assert report_file[0]["final_grade"] == "76.0"
    assert report_file[1]["final_grade"] == "79.0"
    assert captured.out == (
        "Report generated successfully\n"
        "\n"
        "Total students: 2\n"
        "Average final grade: 77.5\n"
        "Highest final grade: 79.0\n"
        "Lowest final grade: 76.0\n"
        "\n"
    )
