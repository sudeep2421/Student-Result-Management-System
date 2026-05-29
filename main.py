import sqlite3

# Create Database and Table
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    mark INTEGER
)
""")

conn.commit()
conn.close()


# Add Student
def add_student():
    name = input("Enter Name: ")
    mark = int(input("Enter Mark: "))

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students(name, mark) VALUES(?, ?)",
        (name, mark)
    )

    conn.commit()
    conn.close()

    print("Student Added")


# View Students
def view_students():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if len(students) == 0:
        print("No students found")
    else:
        print("\nStudent Records")
        print("-" * 30)
        for student in students:
            print(student)

    conn.close()


# Update Student Mark
def update_mark():
    sid = int(input("Enter Student ID: "))
    new_mark = int(input("Enter New Mark: "))

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE students SET mark=? WHERE id=?",
        (new_mark, sid)
    )

    conn.commit()
    conn.close()

    print("Student Updated")


# Delete Student
def delete_student():
    sid = int(input("Enter Student ID: "))

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (sid,)
    )

    conn.commit()
    conn.close()

    print("Student Deleted")


# Grade Calculator
def grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 75:
        return "B"
    elif mark >= 50:
        return "C"
    else:
        return "Fail"


# Menu
while True:
    print("\n===== Student Result Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Marks")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_mark()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")