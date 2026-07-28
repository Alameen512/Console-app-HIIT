import sqlite3

# ================= DATABASE =================
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    matric_number TEXT UNIQUE,
    email TEXT,
    department TEXT,
    age INTEGER,
    faculty TEXT
)
""")
conn.commit()


# ================= FUNCTIONS =================

def add_student():
    matric = input("Enter Matric Number: ")
    email = input("Enter Email: ")
    department = input("Enter Department: ")
    age = int(input("Enter Age: "))
    faculty = input("Enter Faculty: ")

    try:
        cursor.execute(
            "INSERT INTO students(matric_number,email,department,age,faculty) VALUES(?,?,?,?,?)",
            (matric, email, department, age, faculty)
        )
        conn.commit()
        print("\nStudent added successfully!\n")
    except sqlite3.IntegrityError:
        print("\nMatric number already exists!\n")


def view_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    if not rows:
        print("\nNo student records found.\n")
        return

    print("\n================ STUDENTS ================")
    print("ID | Matric | Email | Department | Age | Faculty")
    print("-" * 70)

    for row in rows:
        print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]}")

    print()


def search_student():
    matric = input("Enter Matric Number: ")

    cursor.execute(
        "SELECT * FROM students WHERE matric_number=?",
        (matric,)
    )

    row = cursor.fetchone()

    if row:
        print("\nStudent Found")
        print(f"ID: {row[0]}")
        print(f"Matric Number: {row[1]}")
        print(f"Email: {row[2]}")
        print(f"Department: {row[3]}")
        print(f"Age: {row[4]}")
        print(f"Faculty: {row[5]}\n")
    else:
        print("\nStudent not found.\n")


def update_student():
    matric = input("Enter Matric Number to update: ")

    cursor.execute(
        "SELECT * FROM students WHERE matric_number=?",
        (matric,)
    )

    row = cursor.fetchone()

    if not row:
        print("\nStudent not found.\n")
        return

    email = input("New Email: ")
    department = input("New Department: ")
    age = int(input("New Age: "))
    faculty = input("New Faculty: ")

    cursor.execute("""
        UPDATE students
        SET email=?, department=?, age=?, faculty=?
        WHERE matric_number=?
    """, (email, department, age, faculty, matric))

    conn.commit()
    print("\nStudent updated successfully!\n")


def delete_student():
    matric = input("Enter Matric Number to delete: ")

    cursor.execute(
        "SELECT * FROM students WHERE matric_number=?",
        (matric,)
    )

    row = cursor.fetchone()

    if not row:
        print("\nStudent not found.\n")
        return

    confirm = input(f"Are you sure you want to delete {matric}? (yes/no): ").strip().lower()

    if confirm == "yes":
        cursor.execute(
            "DELETE FROM students WHERE matric_number=?",
            (matric,)
        )
        conn.commit()
        print("\nStudent deleted successfully!\n")
    else:
        print("\nDelete cancelled.\n")


# ================= MENU =================

while True:
    print("=" * 40)
    print("   STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        conn.close()
        print("Goodbye!")
        break

    else:
        print("\nInvalid choice. Try again.\n")