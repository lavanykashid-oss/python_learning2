class Student:

    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def display(self):
        print("\nStudent Details")
        print("Name :", self.name)
        print("Roll :", self.roll)
        print("Marks:", self.marks)


students = []

while True:

    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        name = input("Enter name: ")
        roll = int(input("Enter roll number: "))
        marks = int(input("Enter marks: "))

        s = Student(name, roll, marks)

        students.append(s)

        print("Student Added Successfully!")

    elif choice == "2":

        if len(students) == 0:
            print("No students found")

        else:
            for student in students:
                student.display()

    elif choice == "3":
        print("Program Ended")
        break

    else:
        print("Invalid Choice")