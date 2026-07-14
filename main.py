# store Data in dictionary
Student = {}

while True:
    print("\n====== Student Result Managment =======")
    print("1- Add Student")
    print("2- View Student")
    print("3- Check Result")
    print("4- Exit")
    
    # Add Student 
    choice = input("Select Your Choice:  ")
    if choice == "1":
        name = input("Enter Student Name: ")
        marks = int(input("Enter Student Marks: "))
        Student[name] = marks
        print(f"{name} SuccessFully Added")

    # View Student
    elif choice == "2":
        if not Student:
            print("Student Not Found")
        else:
            for name, marks in Student.items():
                print(name, ":", marks)

    # Check Result
    elif choice == "3":
        name = input("Enter Your Student Name: ")
        if name in Student:
            marks = Student[name]

            if marks >= 40:
                print(name, "PASS: ", marks)
            else:
                print(name, "FAIL: ", marks)

        else:
            print("Student not found")
      
    # Exit
    elif choice == "4":
        print("Existing....")
        break
    else:
        print("Invalid Choice")