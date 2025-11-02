import streamlit as st

# ---------------- Helper Functions ---------------- #

def load_students():
    students = []
    try:
        with open("students.txt", "r") as f:
            for line in f.readlines():
                parts = line.strip().split(",")
                if len(parts) == 5:
                    students.append([p.strip() for p in parts])
    except FileNotFoundError:
        pass
    return students

def save_students(students):
    with open("students.txt", "w") as f:
        for s in students:
            f.write(", ".join(s) + "\n")

def validate_student(student_id, name, age, grade, marks):
    if not student_id.isdigit():
        st.error("ID must be a number.")
        return False
    if len(name.strip()) < 3 or not name.replace(" ", "").isalpha():
        st.error("Name must be at least 3 letters and contain only alphabets.")
        return False
    if not age.isdigit() or not (0 < int(age) < 120):
        st.error("Age must be a positive number less than 120.")
        return False
    if grade.upper() not in ["A", "B", "C", "D", "E", "F"]:
        st.error("Grade must be between A and F.")
        return False
    if not marks.isdigit() or not (0 <= int(marks) <= 100):
        st.error("Marks must be between 0 and 100.")
        return False
    return True

def add_student_file(student_id, name, age, grade, marks):
    students = load_students()
    students.append([student_id, name, age, grade.upper(), marks])
    save_students(students)
    st.success(f"Student '{name}' added successfully!")

def remove_student_file(student_id):
    students = load_students()
    new_students = [s for s in students if s[0] != student_id]
    if len(new_students) == len(students):
        st.error("Student ID not found.")
        return
    save_students(new_students)
    st.success("Student removed successfully!")

def update_student_file(student_id, new_student):
    students = load_students()
    found = False
    for i, s in enumerate(students):
        if s[0] == student_id:
            students[i] = new_student
            found = True
            break
    if not found:
        st.error("Student ID not found.")
        return
    save_students(students)
    st.success("Student updated successfully!")

def search_students_file(search_value, search_by="id"):
    students = load_students()
    results = []
    search_value = search_value.lower()
    for s in students:
        if (search_by=="id" and s[0]==search_value) or (search_by=="name" and search_value in s[1].lower()):
            results.append(s)
    return results

def analyze_data_file():
    students = load_students()
    if not students:
        st.info("No students found.")
        return
    marks_list = [int(s[4]) for s in students]
    average_marks = sum(marks_list)/len(marks_list)
    highest_marks = max(marks_list)
    lowest_marks = min(marks_list)
    top_performer = [s[1] for s in students if int(s[4])==highest_marks][0]
    below_avg = len([m for m in marks_list if m<average_marks])

    st.write(f"**Average Marks:** {average_marks:.1f}")
    st.write(f"**Top Performer:** {top_performer} ({highest_marks})")
    st.write(f"**Students Below Average:** {below_avg}")
    st.write(f"**Highest Marks:** {highest_marks} | **Lowest Marks:** {lowest_marks}")

# ---------------- Streamlit App ---------------- #

st.title("Smart Student Record System")

menu = ["Add Student", "View Students", "Search Student", "Update Student", "Remove Student", "Analyze Data"]
choice = st.sidebar.radio("Menu", menu)  # horizontal=True if you want

# ---- Add Student ----
if choice == "Add Student":
    st.subheader("Add New Student")
    with st.form("add_form"):
        student_id = st.text_input("Student ID")
        name = st.text_input("Name")
        age = st.text_input("Age")
        grade = st.text_input("Grade (A-F)")
        marks = st.text_input("Marks (0-100)")
        submitted = st.form_submit_button("Add Student")
        if submitted:
            if validate_student(student_id, name, age, grade, marks):
                add_student_file(student_id, name, age, grade, marks)

# ---- View Students ----
elif choice == "View Students":
    st.subheader("All Students")
    students = load_students()
    if students:
        st.table(students)
    else:
        st.info("No students found.")

# ---- Search Student ----
elif choice == "Search Student":
    st.subheader("Search Student")
    search_by = st.radio("Search by", ["ID", "Name"])
    search_value = st.text_input("Enter search value")
    if st.button("Search"):
        if search_value.strip():
            results = search_students_file(search_value, search_by.lower())
            if results:
                st.table(results)
            else:
                st.info("No matching students found.")

# ---- Update Student ----
elif choice == "Update Student":
    st.subheader("Update Student")
    student_id = st.text_input("Enter ID of student to update")
    if st.button("Load Student"):
        students = search_students_file(student_id, "id")
        if students:
            s = students[0]
            st.write("Updating student:", s)
            with st.form("update_form"):
                new_id = st.text_input("Student ID", s[0])
                new_name = st.text_input("Name", s[1])
                new_age = st.text_input("Age", s[2])
                new_grade = st.text_input("Grade", s[3])
                new_marks = st.text_input("Marks", s[4])
                submitted = st.form_submit_button("Update Student")
                if submitted:
                    if validate_student(new_id, new_name, new_age, new_grade, new_marks):
                        update_student_file(student_id, [new_id, new_name, new_age, new_grade.upper(), new_marks])
        else:
            st.error("Student ID not found.")

# ---- Remove Student ----
elif choice == "Remove Student":
    st.subheader("Remove Student")
    student_id = st.text_input("Enter Student ID to remove")
    if st.button("Remove"):
        if student_id.strip():
            remove_student_file(student_id)

# ---- Analyze Data ----
elif choice == "Analyze Data":
    st.subheader("Student Data Analysis")
    analyze_data_file()
