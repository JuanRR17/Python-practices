import pytest
from main import generate_report
from main import read_file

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
    with pytest.raises(ValueError):
        list(read_file(str(csv_file)))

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
    output = list(read_file(str(csv_file)))
    assert output[0]["student_id"] == "103"
    assert output[1]["student_id"] == "102"
    assert output[2]["student_id"] == "101"
    
# Test that if a student lack a field it will return an exception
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
    with pytest.raises(ValueError):
        list(read_file(str(csv_file)))