from student_manager import StudentSystem

system = StudentSystem()

while True:
    print("\n--- Student System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ").strip()

    if not choice.isdigit():
        print("❌ Please enter a valid number")
        continue

    choice = int(choice)

    if choice == 1:
        system.add_student()

    elif choice == 2:
        system.view_students()

    elif choice == 3:
        system.search_student()

    elif choice == 4:
        system.delete_student()

    elif choice == 5:
        print("Exiting...")
        break

    else:
        print("Invalid choice")