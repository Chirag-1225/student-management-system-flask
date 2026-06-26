import json

class StudentSystem:

    def add_student(self):

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        marks = int(input("Enter Marks: "))

        student = {
            "name": name,
            "age": age,
            "marks": marks
        }

        try:
            with open("student.json", "r") as file:
                students = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            students = []

        students.append(student)

        with open("student.json", "w") as file:
            json.dump(students, file, indent=4)

        print("Student Added Successfully")

    def view_students(self):

        try:
            with open("student.json", "r") as file:
                students = json.load(file)

            if not students:
                print("No students found")
                return

            for student in students:
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Marks:", student["marks"])
                print()

        except (FileNotFoundError, json.JSONDecodeError):
            print("No student records found!")

    def search_student(self):

        name = input("Enter name to search: ")

        try:
            with open("student.json", "r") as file:
                students = json.load(file)

            found = False

            for student in students:
                if student["name"].lower() == name.lower():
                    print("Found:", student)
                    found = True
                    break

            if not found:
                print("Student Not Found")

        except (FileNotFoundError, json.JSONDecodeError):
            print("No file exists yet!")

    def delete_student(self):

        name = input("Enter name to delete: ")

        try:
            with open("student.json", "r") as file:
                students = json.load(file)

            updated_students = []
            found = False

            for student in students:
                if student["name"].lower() != name.lower():
                    updated_students.append(student)
                else:
                    found = True

            with open("student.json", "w") as file:
                json.dump(updated_students, file, indent=4)

            if found:
                print("Student Deleted Successfully")
            else:
                print("Student Not Found")

        except (FileNotFoundError, json.JSONDecodeError):
            print("No student records found!")