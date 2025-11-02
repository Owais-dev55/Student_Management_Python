import streamlit as st
import pandas as pd
import plotly.express as px
import os

# ---------------- Helper Functions ---------------- #

DATA_FILE = "students.txt"

def load_students():
    students = []
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            for line in f.readlines():
                parts = line.strip().split(",")
                if len(parts) == 5:
                    students.append([p.strip() for p in parts])
    return students

def save_students(students):
    with open(DATA_FILE, "w") as f:
        for s in students:
            f.write(", ".join(s) + "\n")

def validate_student(student_id, name, age, grade, marks):
    if not student_id.isdigit(): return False, "ID must be a number."
    if len(name.strip()) < 3 or not name.replace(" ","").isalpha(): return False, "Name must be 3+ letters."
    if not age.isdigit() or not (0 < int(age) < 120): return False, "Age must be 0-120."
    if grade.upper() not in ["A","B","C","D","E","F"]: return False, "Grade A-F only."
    if not marks.isdigit() or not (0 <= int(marks) <= 100): return False, "Marks 0-100."
    return True, ""

def add_student(student_id, name, age, grade, marks):
    students = load_students()
    students.append([student_id, name, age, grade.upper(), marks])
    save_students(students)
    st.success(f"✅ Student '{name}' added!")

def remove_student(student_id):
    students = load_students()
    new_students = [s for s in students if s[0] != student_id]
    if len(new_students) == len(students):
        st.error("❌ Student ID not found.")
    else:
        save_students(new_students)
        st.success(f"✅ Student ID {student_id} removed!")

def update_student(student_id, new_student):
    students = load_students()
    found = False
    for i, s in enumerate(students):
        if s[0] == student_id:
            students[i] = new_student
            found = True
            break
    if found:
        save_students(students)
        st.success(f"✅ Student ID {student_id} updated!")
    else:
        st.error("❌ Student ID not found.")

def search_students(value, by="id"):
    students = load_students()
    results = []
    for s in students:
        if by == "id" and s[0] == value:
            results.append(s)
        elif by == "name" and value.lower() in s[1].lower():
            results.append(s)
    return results

def analyze_data():
    students = load_students()
    if not students:
        st.info("No students found.")
        return

    df = pd.DataFrame(students, columns=["ID", "Name", "Age", "Grade", "Marks"])
    df["Marks"] = df["Marks"].astype(int)
    avg_marks = df["Marks"].mean()
    top_student = df.loc[df["Marks"].idxmax()]["Name"]
    below_avg = len(df[df["Marks"] < avg_marks])

    col1, col2, col3 = st.columns(3)
    col1.metric("Average Marks", f"{avg_marks:.1f}")
    col2.metric("Top Performer", top_student)
    col3.metric("Below Average", below_avg)

    # Marks Bar Chart
    st.subheader("Marks Distribution")
    fig = px.bar(df, x="Name", y="Marks", color="Grade", text="Marks", color_discrete_sequence=px.colors.qualitative.Bold)
    st.plotly_chart(fig, use_container_width=True)

    # Grade Pie Chart
    st.subheader("Grades Distribution")
    grade_counts = df["Grade"].value_counts().reset_index()
    grade_counts.columns = ["Grade", "Count"]
    fig2 = px.pie(grade_counts, names="Grade", values="Count", color="Grade", color_discrete_sequence=px.colors.qualitative.Set3)
    st.plotly_chart(fig2, use_container_width=True)

# ---------------- Streamlit App ---------------- #

st.set_page_config(page_title="Smart Student System", layout="wide")
st.title("🎓 Smart Student Record System")

menu = ["Add Student", "View Students", "Search Student", "Update Student", "Remove Student", "Analyze Data"]
choice = st.sidebar.radio("Menu", menu)

# ---- ADD STUDENT ----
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
            valid, msg = validate_student(student_id, name, age, grade, marks)
            if valid:
                add_student(student_id, name, age, grade, marks)
            else:
                st.error(msg)

# ---- VIEW STUDENTS ----
elif choice == "View Students":
    st.subheader("All Students")
    students = load_students()
    if students:
        df = pd.DataFrame(students, columns=["ID", "Name", "Age", "Grade", "Marks"])
        for _, s in df.iterrows():
            st.markdown(f"**{s['Name']}** | ID: {s['ID']} | Grade: {s['Grade']} | Marks: {s['Marks']}")
            st.progress(int(s["Marks"]))
            st.markdown("---")
    else:
        st.info("No students found.")

# ---- SEARCH STUDENT ----
elif choice == "Search Student":
    st.subheader("Search Student")
    search_by = st.radio("Search by", ["ID", "Name"])
    search_value = st.text_input("Enter search value")
    if st.button("Search"):
        if search_value.strip():
            results = search_students(search_value, search_by.lower())
            if results:
                for s in results:
                    st.success(f"{s[1]} | ID: {s[0]} | Grade: {s[3]} | Marks: {s[4]}")
                    st.progress(int(s[4]))
            else:
                st.info("No matching students found.")

elif choice == "Update Student":
    st.subheader("Update Student")
    student_id = st.text_input("Enter ID of student to update")

    # Step 1: Load student only once
    if st.button("Load Student"):
        students = search_students(student_id, "id")
        if students:
            st.session_state["student_to_edit"] = students[0]
            st.success(f"Loaded: {students[0][1]} (ID: {students[0][0]})")
        else:
            st.error("❌ Student ID not found.")

    # Step 2: If a student is loaded, show editable form
    if "student_to_edit" in st.session_state:
        s = st.session_state["student_to_edit"]

        with st.form("update_form"):
            st.text_input("Student ID (unchangeable)", s[0], disabled=True)
            new_name = st.text_input("Name", s[1])
            new_age = st.text_input("Age", s[2])
            new_grade = st.text_input("Grade (A-F)", s[3])
            new_marks = st.text_input("Marks (0-100)", s[4])

            submitted = st.form_submit_button("Update Student")
            if submitted:
                valid, msg = validate_student(s[0], new_name, new_age, new_grade, new_marks)
                if valid:
                    update_student(s[0], [s[0], new_name, new_age, new_grade.upper(), new_marks])
                    st.session_state.pop("student_to_edit")  # Clear after update
                    st.success(f"✅ Student '{new_name}' updated successfully!")
                else:
                    st.error(msg)

# ---- REMOVE STUDENT ----
elif choice == "Remove Student":
    st.subheader("Remove Student")
    student_id = st.text_input("Enter Student ID to remove")
    if st.button("Remove"):
        if student_id.strip():
            remove_student(student_id)

# ---- ANALYZE DATA ----
elif choice == "Analyze Data":
    analyze_data()
