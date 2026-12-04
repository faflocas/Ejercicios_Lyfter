import csv
from actions import student_exists


def export_students(students):
    headers = [ 
        "name", 
        "section", 
        "spanish_grade",
        "english_grade", 
        "social_studies_grade",
        "science_grade"
    ]
    with open("students.csv", "w", encoding="utf-8", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers)
        writer.writeheader()
        for student in students:
            writer.writerow(student)
    print("The student list has been exported as a CSV file.")


def import_students(students):
    try:
        with open("students.csv", "r", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            for student in reader:
                student["spanish_grade"] = float(student["spanish_grade"])
                student["english_grade"] = float(student["english_grade"])
                student["social_studies_grade"] = float(student["social_studies_grade"])      
                student["science_grade"] = float(student["science_grade"])
                if not student_exists(students, student["name"], student["section"]):
                    students.append(student)
                else:
                    print("Student already registered")
    except FileNotFoundError:
        print("No CSV file found.")
    return students
    