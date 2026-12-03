from student_registration import register_students
from actions import display_students, display_top_3, display_overall_average, is_valid_name, is_valid_section, student_exists, delete_student, display_failing_students
from menu import show_menu
from data import export_students, import_students


def main():
    students = []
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

    


if __name__ == "__main__":
    main()