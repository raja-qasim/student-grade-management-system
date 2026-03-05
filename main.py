# Student Grade Management System

student_grades = {}

def add_student(name, grade):
    # check if student already exists
    if name in student_grades:
        print("Student already exists!")
    else:
        student_grades[name] = grade
        print(name, "added successfully.")

def update_student(name, grade):
    # update only if student exists
    if name in student_grades:
        student_grades[name] = grade
        print(name, "marks updated to", grade)
    else:
        print("Student not found!")

def delete_student(name):
    # delete student if exists
    if name in student_grades:
        del student_grades[name]
        print(name, "deleted successfully.")
    else:
        print("Student not found!")

def display_all_students():
    # display all students
    if len(student_grades) == 0:
        print("No students added yet.")
    else:
        print("\nStudent List:")
        for name, grade in student_grades.items():
            print(name, ":", grade)

def main():
    while True:
        print("\n===== Student Grade Management System =====")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. View All Students")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        if choice == 1:
            name = input("Enter student name: ")
            try:
                grade = int(input("Enter student grade: "))
                add_student(name, grade)
            except ValueError:
                print("Grade must be a number!")

        elif choice == 2:
            name = input("Enter student name: ")
            try:
                grade = int(input("Enter new grade: "))
                update_student(name, grade)
            except ValueError:
                print("Grade must be a number!")

        elif choice == 3:
            name = input("Enter student name: ")
            delete_student(name)

        elif choice == 4:
            display_all_students()

        elif choice == 5:
            print("Program ended.")
            break

        else:
            print("Invalid choice! Please select 1-5.")


main()