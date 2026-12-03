from actions import get_student_info


def register_students (students):
    while True:
        student = get_student_info(students)
        students.append(student)
        while True:
            continue_input = input("Would you like to add another student? (yes/no)").lower()
            if continue_input == "yes":
                break
            elif continue_input == "no":
                break
            else:
                print("Invalid input please try again")
        if continue_input == "no":
            break
    return students


