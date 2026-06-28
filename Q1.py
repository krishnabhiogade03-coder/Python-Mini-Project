students = {}

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "B+"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    else:
        return "F"

def add_student():
    roll_no = int(input("Enter the roll number :-"))

    if roll_no in students:
        print("Roll number already exits")
        return
    
    name = input("Enter the Name :")

    marks = []
    for i in range(5):
        mark = float(input(f"Enter the marks of subject {i+1}: "))
        marks.append(mark)
    percentage = sum(marks) / 5
    grade = calculate_grade(percentage)

    students[roll_no] = {
        "name": name,
        "marks": marks,
        "percentage": percentage,
        "grade": grade
    }
    print("Student Added Successfully.")

def view_all():
    if not students:
        print("No records found")
        return
    
    for roll_no, data in students.items():
        print("Roll_no :", roll_no)
        print("Name :", data["name"])
        print("Marks :", data["marks"])
        print("Percentage :", data["percentage"])
        print("Grade :", data["grade"])

def search_students():
    roll_no = int(input("Enter the roll_no to search:-"))

    if roll_no in students:
        data = students[roll_no]
        print("Name :", data["name"])
        print("Marks :", data["marks"])
        print("Percentage :", data["percentage"])
        print("Grade :", data["grade"])
    else:
        print("Student Not Found")

def update_student():
    roll_no = int(input("Enter the roll number to update :"))
    if roll_no in students:
        name = input("Enter the New Name :")

        marks = []
        for i in range(5):
            mark = float(input(f"Enter the New Marks of subject {i+1}: "))
            marks.append(mark)

        percentage = sum(marks) / 5
        grade = calculate_grade(percentage)

        students[roll_no] = {
            "name": name,
            "marks": marks,
            "percentage": percentage,
            "grade": grade
        }

        print("Recorded Updated Successfully")
    else:
        print("Student Not Found")

def delete_student():
    roll_no = int(input("Enter the roll no to delete :-"))

    if roll_no in students:
        del students[roll_no]
        print("Record Deleted Successfully")
    else:
        print("Student Not Found")

while True:
    print("\n====Student Management System====")
    print("1. Add Student")
    print("2. View All")
    print("3. Search")
    print("4. Update")
    print("5. Delete")
    print("6. Exit")
    
    choice = int(input("Enter Your Choice :-"))
    if(choice == 1):
        add_student()

    elif(choice == 2):
        view_all()

    elif(choice == 3):
        search_students()

    elif(choice == 4):
        update_student()

    elif(choice == 5):
        delete_student()

    elif(choice == 6):
        print("Exiting Program....")
        break
    else:
        print("\nInvaild Choice")