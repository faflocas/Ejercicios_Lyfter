from student_registration import register_students
from actions import display_students, display_top_3, display_overall_average, is_valid_name, is_valid_section, student_exists, delete_student, display_failing_students
from data import export_students, import_students


def show_menu():
    print("^^^^ Student Management System ^^^^")
    print("1. Add Students")
    print("2. Display all students")
    print("3. Display top 3 students")
    print("4. Display overall average")
    print("5. Exports students to CSV")
    print("6. Import students from CSV")
    print("7. Delete student")
    print("8. See failing students")
    print("9. Exit")
    while True:
        try:
            choice =  int(input("Please select an option displayed above "))
            if choice not in range (1,10):
                raise ValueError ("Invalid option")
        except ValueError:
            print("Please try again")
        else:
            break
    return choice 


def run_menu(students):
    while True:
        choice = show_menu()
        if choice == 9:
            break
        elif choice ==1:
            students = register_students(students)
        elif choice ==2:
            display_students(students)
        elif choice ==3:
            display_top_3(students)
        elif choice ==4:
            display_overall_average(students)
        elif choice == 5:
            export_students(students)
        elif choice == 6:
            students = import_students(students)
        elif choice == 7:
            students = delete_student(students)
        elif choice == 8:
            display_failing_students(students)
