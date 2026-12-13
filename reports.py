
import csv
from pathlib import Path

from student import AIUStudent, ScholarshipStudent
from performance_analyzer import PerformanceAnalyzer


def load_students(csv_file):
    students = []

    with open(csv_file, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_columns = {
            "StudentID", "FName", "LName", "Programme",
            "Math", "English", "Science"
        }

        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("CSV file has missing columns.")

        for row in reader:

            marks = {
                "Math": float(row["Math"]),
                "English": float(row["English"]),
                "Science": float(row["Science"])
            }

            average = sum(marks.values()) / len(marks)

            if average >= 85:
                student = ScholarshipStudent(
                    row["StudentID"],
                    row["FName"],
                    row["LName"],
                    row["Programme"],
                    marks
                )
            else:
                student = AIUStudent(
                    row["StudentID"],
                    row["FName"],
                    row["LName"],
                    row["Programme"],
                    marks
                )

            students.append(student)

    if not students:
        raise ValueError("The CSV file contains no student records.")

    return students


def generate_report(students, analyzer, output_file):

    lines = []

    lines.append("=" * 50)
    lines.append("STUDENT PERFORMANCE ANALYSIS REPORT")
    lines.append("=" * 50)

    for student in students:

        lines.append("")
        lines.append(f"Student ID: {student.student_id}")
        lines.append(f"Name: {student.full_name}")
        lines.append(f"Programme: {student.programme}")

        for subject, mark in student.marks.items():
            lines.append(f"{subject}: {mark}")

        lines.append(f"Average: {student.average_score():.2f}%")
        lines.append(f"Grade: {student.grade()}")
        lines.append(f"Student Type: {student.student_type_info()}")

    highest = analyzer.highest_average()
    lowest = analyzer.lowest_average()

    lines.append("")
    lines.append("=" * 50)
    lines.append("CLASS PERFORMANCE SUMMARY")
    lines.append("=" * 50)

    lines.append(
        f"Highest Average: {highest.full_name} "
        f"({highest.average_score():.2f}%)"
    )

    lines.append(
        f"Lowest Average: {lowest.full_name} "
        f"({lowest.average_score():.2f}%)"
    )

    lines.append(
        f"Class Average: {analyzer.class_average():.2f}%"
    )

    report = "\n".join(lines)

    Path(output_file).write_text(report, encoding="utf-8")

    return report


def main():

    folder = Path(__file__).resolve().parent

    csv_file = folder / "students.csv"
    report_file = folder / "performance_report.txt"

    try:
        students = load_students(csv_file)

        analyzer = PerformanceAnalyzer(students)

        # Demonstrating polymorphism
        print("\nPOLYMORPHISM DEMONSTRATION")

        for student in students:
            print(student.student_type_info())

        # Demonstrating flexible arguments
        print("\nFLEXIBLE ARGUMENT DEMONSTRATION")

        average = AIUStudent.calculate_average(70, 80, 90)

        print(f"Average of 70, 80 and 90: {average:.2f}")

        report = generate_report(
            students, analyzer, report_file
        )

        print("\n" + report)

        print("\nReport saved successfully!")

    except (FileNotFoundError, ValueError, KeyError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
