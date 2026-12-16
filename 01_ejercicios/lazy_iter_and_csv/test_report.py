import pytest
from main import generate_report
from main import read_file
from main import validate_score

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
        list(read_file(str(csv_file), {"student_id", "first_name", "last_name"}))

# Test empty csv
def test_read_file_empty_csv(tmp_path):
    #Arrange
    csv_file = tmp_path / "students.csv"
    csv_file.write_text("")

    #Act and Assert
    with pytest.raises(ValueError, match = "CSV file is empty or has no header"):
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
        list(read_file(str(csv_file), {"student_id", "exam_score", "project_score"}))

# Test scores validation
def test_score_validation():

    with pytest.raises(ValueError, match = "Score value not valid"):
        validate_score("abc")
    #When an expected Error is found, "with" exits the block, so we need to do them separately
    with pytest.raises(ValueError, match = "Score value not valid"):
        validate_score("")
        
    with pytest.raises(ValueError, match = "Score value not valid"):
        validate_score("nan")
    
    with pytest.raises(ValueError, match = "Score value not valid"):
        validate_score("inf")
    
    with pytest.raises(ValueError, match = "Score value not valid"):
        validate_score("-inf")

    with pytest.raises(ValueError, match = "Score value not valid"):
        validate_score("-1")

    with pytest.raises(ValueError, match = "Score value not valid"):
        validate_score("101")

    assert validate_score("85") == 85.0
    assert validate_score("75.5") == 75.5
    assert validate_score("0") == 0
    assert validate_score("100") == 100
    assert validate_score("50.5") == 50.5
    
