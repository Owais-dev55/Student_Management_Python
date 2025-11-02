def add_student():
    student_id, name, age, grade, marks = validate_input()

    with open("students.txt", "a") as f:
        f.write(f"{student_id}, {name}, {age}, {grade}, {marks}\n")

    print(f"\nStudent '{name}' added successfully!\n")

def remove_student(student_id):
    print("Removing student with ID:", student_id)

    if student_id.strip() == "":
        print("Invalid student ID!")
        return
    if not student_id.isdigit():
        print("Invalid student ID! It should be a number.")
        return
    try:
        with open("students.txt", "r") as f:
            lines = f.readlines()

        if len(lines) == 0:
            print("No students found.")
            return

        new_lines = []
        found = False

        for line in lines:
            if not line.startswith(f"{student_id},"):
                new_lines.append(line)
            else:
                found = True

        f = open("students.txt", "w")
        for line in new_lines:
            f.write(line)
        f.close()

        if found:
            print("Student removed successfully!")
        else:
            print("Student ID not found.")

    except FileNotFoundError:
        print("File not found! Please add a student first.")

def view_students():
    print("\nViewing all students...")

    try:
        f = open("students.txt", "r")
        lines = f.readlines()

        if len(lines) == 0:
            print("No students found.")
        else:
            for line in lines:
                print(line.strip())

        f.close()

    except FileNotFoundError:
        print("File not found! Please add a student first.")

def search_student():
    print("Search student by:")
    print("1. Student ID")
    print("2. Student Name")
    
    choice = input("Enter your choice (1 or 2): ")
    
    if choice == "1":
        student_id = input("Enter student ID: ")
        if not student_id.isdigit():
            print("Invalid student ID! It should be a number.")
            return
        search_value = student_id
        search_by = "id"
    elif choice == "2":
        name = input("Enter student name: ").strip().lower()
        if len(name) < 3:
            print("Name must be at least 3 characters.")
            return
        search_value = name
        search_by = "name"
    else:
        print("Invalid choice! Please select 1 or 2.")
        return

    print("Searching for a student...")
    found = False
    try:
        with open("students.txt", "r") as f:
            lines = f.readlines()
            for line in lines:
                parts = line.strip().split(",")
                if len(parts) < 5:
                    continue

                student_id_line = parts[0].strip()
                name_line = parts[1].strip().lower()

                if (search_by == "id" and student_id_line == search_value) or \
                   (search_by == "name" and search_value in name_line):
                    print("Student found:", line.strip())
                    found = True

        if not found:
            print("Student not found.")
    except FileNotFoundError:
        print("File not found! Please add a student first.")

def update_student(student_id):
    if student_id.strip() == "":
        print("Invalid student ID!")
        return
    if not student_id.isdigit():
        print("Invalid student ID! It should be a number.")
        return

    print("Updating student with ID:", student_id)

    try:
        with open("students.txt", "r") as f:
            lines = f.readlines()

        if len(lines) == 0:
            print("No students found.")
            return

        found = False
        for i, line in enumerate(lines):
            if line.startswith(f"{student_id},"):
                print("Enter new student details (ID cannot be changed):")
                _, name, age, grade, marks = validate_input_without_id()
                updated_line = f"{student_id}, {name}, {age}, {grade}, {marks}\n"
                lines[i] = updated_line
                found = True
                break

        if found:
            with open("students.txt", "w") as f:
                f.writelines(lines)
            print("Student updated successfully!")
        else:
            print("Student ID not found.")

    except FileNotFoundError:
        print("File not found! Please add a student first.")
def validate_input_without_id():
    while True:
        name = input("Enter student name: ")
        if len(name.strip()) >= 3 and name.replace(" ", "").isalpha():
            break
        print("Name must be at least 3 letters and contain only alphabets.")

    while True:
        age = input("Enter student age: ")
        if age.isdigit() and 0 < int(age) < 120:
            break
        print("Age must be a positive number less than 120.")

    while True:
        grade = input("Enter student grade (A–F): ").upper()
        if grade in ["A", "B", "C", "D", "E", "F"]:
            break
        print("Grade must be between A and F.")

    while True:
        marks = input("Enter student marks (0–100): ")
        if marks.isdigit() and 0 <= int(marks) <= 100:
            break
        print("Marks must be between 0 and 100.")

    return None, name, age, grade, marks


def analyze_data():
    print("\n--- Data Analysis ---")

    try:
        f = open("students.txt", "r")
        lines = f.readlines()
        f.close()

        if len(lines) == 0:
            print("No students found.")
            return

        marks_list = []
        names = []

        for line in lines:
            parts = line.strip().split(",")
            if len(parts) < 5:
                continue
            name = parts[1].strip()
            marks = int(parts[4].strip())
            marks_list.append(marks)
            names.append((name, marks))

        total_students = len(marks_list)
        average_marks = sum(marks_list) / total_students
        highest_marks = max(marks_list)
        lowest_marks = min(marks_list)

        top_perfomer = ""
        for name, marks in names:
            if marks == highest_marks:
                top_perfomer = name
                break

        below_avg = 0
        for m in marks_list:
            if m < average_marks:
                below_avg += 1

        print(f"Average Marks: {average_marks:.1f}")
        print(f"Top Performer: {top_perfomer} ({highest_marks})")
        print(f"Students Below Average: {below_avg}")
        print(f"Highest Marks: {highest_marks} | Lowest: {lowest_marks}")

    except FileNotFoundError:
        print("File not found! Please add a student first.")

def validate_input():
    while True:
        student_id = input("Enter student ID: ")
        if student_id.isdigit():
            break
        print("ID must be a number.")

    while True:
        name = input("Enter student name: ")
        if len(name.strip()) >= 3 and name.replace(" ", "").isalpha():
            break
        print("Name must be at least 3 letters and contain only alphabets.")

    while True:
        age = input("Enter student age: ")
        if age.isdigit() and 0 < int(age) < 120:
            break
        print("Age must be a positive number less than 120.")

    while True:
        grade = input("Enter student grade (A–F): ").upper()
        if grade in ["A", "B", "C", "D", "E", "F"]:
            break
        print("Grade must be between A and F.")

    while True:
        marks = input("Enter student marks (0–100): ")
        if marks.isdigit() and 0 <= int(marks) <= 100:
            break
        print("Marks must be between 0 and 100.")

    return student_id, name, age, grade, marks

def main():
    while True:
        print("\n====== Smart Student Record Analyzer ======")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. View Students")
        print("4. Search Student")
        print("5. Update Student")
        print("6. Analyzing Student Data")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if not choice.isdigit():
            print("Invalid choice! Please select a number between 1 and 7.")
            continue

        choice = int(choice)

        if choice == 1:
            add_student()
        elif choice == 2:
            student_id = input("Enter student ID to remove: ")
            remove_student(student_id)
        elif choice == 3:
            view_students()
        elif choice == 4:
            search_student()
        elif choice == 5:
            student_id = input("Enter student ID to update: ")
            update_student(student_id)
        elif choice == 6:
            analyze_data()
        elif choice == 7:
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice! Please select a number between 1 and 7.")


main()
        