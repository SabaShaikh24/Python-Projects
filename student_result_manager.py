student = {}
print("---------------Student Manager App---------------")
while True:
    print("1.Add Student")
    print("2.View  Students")
    print("3.Check Student Result")
    print("4.Delete Student Entry")
    print("5.Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter Student name: ")
        marks = int(input("Enter Student marks"))
        roll_no = int(input("Enter Student Roll No: "))
        student[roll_no] = {"name":name,"marks":marks}
        print(f"{name} Added successfully ")
    elif choice == '2':
            for  roll_no ,detail in student.items():
                print(roll_no, ":" , detail["name"], ":" ,detail["marks"])
            if not student :
                print("No record found")
       
    elif choice == '3':
        roll_no = int(input("Enter the Student Roll no: "))
        if roll_no in student:
            marks = student[roll_no]["marks"]
            if marks >= 40:
                print("Pass :)")
            else:
                print("Fail :<")
        else:
            print("Student  Not Found!")
    elif choice == '4':
        roll_no = int(input("Enter The roll no of Student to remove: "))
        if roll_no in student:
            student.pop(roll_no)
            print("Student Remove Successfully")
        else:
            print("Student No Found")
    elif choice == '5':
        print("Exiting...")
        break
    else:
        print("Invalid Input")