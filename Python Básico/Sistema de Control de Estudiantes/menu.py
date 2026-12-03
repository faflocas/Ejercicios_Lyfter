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
            if choice not in range (1,8):
                raise ValueError ("Invalid option")
        except ValueError:
            print("Please try again")
        else:
            break
    return choice 
