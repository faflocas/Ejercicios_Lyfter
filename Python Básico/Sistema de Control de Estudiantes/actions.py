def get_grade(subject):
    while True:
        try:
            answer= float(input(f"Please input your grade for {subject}: "))
            if not 0<= answer <=100:
                raise ValueError("Invalid grade")
            return answer
        except ValueError:
            print("Enter a valid grade")


def get_student_identity():
    while True:
        student_name = input("Please state your name: ")
        if is_valid_name(student_name):
            break
        else:
                print("Invalid name")
    while True:
        student_section = input("Please state your section: ").strip()
        if is_valid_section(student_section):
            break
        else:
            print("Invalid section")
    return student_name, student_section


def get_student_info(students):
    while True:
        student_name, student_section = get_student_identity()
        if student_exists(students, student_name, student_section):
            print("The student is already registered")
        else:
            break
    spanish_grade = get_grade("Spanish")
    english_grade = get_grade("English")
    social_studies_grade = get_grade("Social Studies")
    science_grade = get_grade("Science")
    student_dict = {
        "name": student_name,
        "section": student_section,
        "spanish_grade": spanish_grade,
        "english_grade": english_grade,
        "social_studies_grade": social_studies_grade,
        "science_grade": science_grade
    }
    return student_dict


def is_valid_name(name):
    name = name.strip()
    name_without_spaces = name.replace(" ", "")
    return name_without_spaces.isalpha()


def is_valid_section(section):
    valid_section = len(section) == 3 and section[0:2].isnumeric() and section[2].isalpha()
    return valid_section 


def student_exists(students, name, section):
    for student in students:
        if student["name"].upper() == name.upper() and student["section"].upper() == section.upper():
            return True
    return False     
            

def display_students(students):
    if not students:
        print("No students registered yet")
        return 
    for student in students:
        print (f'Name: {student["name"]}')
        print (f'Section: {student["section"]}') 
        print (f'Spanish grade: {student["spanish_grade"]}') 
        print (f'English grade: {student["english_grade"]}') 
        print (f'Social Studies grade: {student["social_studies_grade"]}') 
        print (f'Science grade: {student["science_grade"]}')
        grade_average = calculate_average(student)
        print (f'Grade average: {grade_average:.2f}')
        print("---------------------------")


def calculate_average(student_dict):
    spanish = student_dict["spanish_grade"]
    english = student_dict["english_grade"]
    social_studies = student_dict["social_studies_grade"]
    science = student_dict["science_grade"]
    total = spanish + english + social_studies + science
    average = total / 4
    return average


def display_top_3(students):
    if not students:
        print ("No students registered")
        return
    
    first= None
    second= None
    third = None
    for student in students:
        grade_average = calculate_average(student)
        if first is None:
            first = student
        elif grade_average > calculate_average(first):
            third = second
            second = first
            first = student
        elif second is None:
            second = student
        elif grade_average > calculate_average(second):
            third = second
            second = student
        elif third is None:
            third = student
        elif grade_average > calculate_average(third):
            third = student
    if first is not None:
            print (f'Name: {first ["name"]}')
            grade_average = calculate_average(first)
            print (f'Grade average: {grade_average:.2f}')
    if second is not None:
            print (f'Name: {second ["name"]}')
            grade_average = calculate_average(second)
            print (f'Grade average: {grade_average:.2f}')
    if third is not None:
            print (f'Name: {third ["name"]}')
            grade_average = calculate_average(third)
            print (f'Grade average: {grade_average:.2f}')
            

def display_overall_average(students):
    if not students:
        print ("No students registered")
        return
    total_average = 0
    for student in students:
        total_average = total_average + calculate_average(student)
    overall_average = total_average / len(students)
    print (f'Overall average: {overall_average:.2f}')


def delete_student(students):
    student_name, student_section = get_student_identity()
    if student_exists(students, student_name, student_section):
        for student in students: 
            if student["name"].upper() == student_name.upper() and student["section"].upper() == student_section.upper():
                while True:
                    confirmation = input(" Are you sure you want to delete the student? (yes/no)").lower()
                    if confirmation == "yes":
                        students.remove(student)
                        print("Student deleted successfully")
                        break
                    elif confirmation=="no":
                        print("Deletion cancelled")
                        break
                    else:
                        print("Invalid input")
                return students
    else:
        print("Student not found")
        return students


def display_failing_students(students):
    failing_student= False
    for student in students:
        if student["spanish_grade"] < 60 or student["english_grade"] < 60  or student["social_studies_grade"] < 60 or student["science_grade"] < 60:
            failing_student = True 
            print(f"{student ["name"]} - {student["section"]}")
            if student["spanish_grade"] < 60:
                print(f"Spanish: {student['spanish_grade']}")
            if student["english_grade"] < 60:
                print(f"English: {student['english_grade']}") 
            if student["social_studies_grade"] < 60:
                print(f"Social Studies: {student['social_studies_grade']}")
            if student["science_grade"] < 60:
                print(f"Science: {student['science_grade']}")   
    if not failing_student:
        print("No failing students found.")