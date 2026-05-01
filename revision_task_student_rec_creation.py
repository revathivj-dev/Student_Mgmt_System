def save_data(students, filename="students.txt"):
    with open(filename, "w") as f:
        for sid, info in students.items():
            grades_str = ",".join(map(str, info["grades"]))
            line = f"{sid}|{info['name']}|{info['age']}|{grades_str}\n"
            f.write(line)
    print("💾 Data saved to text file.")

def load_data(filename="students.txt"):
    students = {}
    try:
        with open(filename, "r") as f:
            for line in f:
                sid, name, age, grades_str = line.strip().split("|")
                students[int(sid)] = {
                    "name": name,
                    "age": int(age),
                    "grades": list(map(int, grades_str.split(",")))
                }
    except FileNotFoundError:
        print("⚠️ No existing data file found. Starting fresh.")
    return students

def parse_grades():
    grades_input = input("Enter grades separated by space or comma: ")
    try:
        return [int(g) for g in grades_input.replace(",", " ").split()]
    except ValueError:
        print("❌ Invalid grade input! Please enter only numbers.")
        return []
    
def add_student(students, student_id, name, age, grades):
    """Add a new student to the dictionary."""
    if student_id in students:
        print("❌ Student ID already exists!")
    else:
        students[student_id] = {"name": name, "age": age, "grades": grades}
        print(f"✅ Student {name} added successfully!")


def delete_student(students, student_id):
    """Delete a student from the dictionary by ID."""
    try:
        removed = students.pop(student_id)
        print(f"✅ Student {removed['name']} deleted successfully!")
    except KeyError:
        print("❌ Student ID not found!")

def update_student(students, student_id, field, value):
    """Update a student's details by ID."""
    if student_id in students:
        if field in students[student_id]:
            students[student_id][field] = value
            print(f"✅ Student {student_id} {field} updated successfully!")
        else:
            print("❌ Invalid field! Use 'name', 'age', or 'grades'.")
    else:
        print("❌ Student not found!")

def search_student(students, student_id):
    """Search for a student by ID."""
    if student_id in students:
        student = students[student_id]
        avg = sum(student["grades"]) / len(student["grades"])
        performance = categorize_performance(student["grades"])
        print("\n--- Student Record ---")
        print(f"ID         : {student_id}")
        print(f"Name       : {student['name']}")
        print(f"Age        : {student['age']}")
        print(f"Grades     : {student["grades"]}")
        print(f"Average    : {avg:.2f}")
        print(f"Performance: {performance}")
    else:
        print("❌ Student not found!")

def report_by_name(students):
    """Return students sorted alphabetically by name."""
    sorted_students = sorted(students.items(), key=lambda x: x[1]["name"])
    report = "\n--- Report by Name ---\n"
    for sid, info in sorted_students:
        report += f"ID: {sid}, Name: {info['name']}, Age: {info['age']}, Grades: {info['grades']}\n"
    return report
def report_by_performance(students):
    """Return students sorted by average grade (descending)."""
    sorted_students = sorted(
        students.items(),
        key=lambda x: sum(x[1]["grades"]) / len(x[1]["grades"]),
        reverse=True
    )
    report = "\n--- Report by Performance ---\n"
    for sid, info in sorted_students:
        avg = sum(info["grades"]) / len(info["grades"])
        performance = categorize_performance(info["grades"])
        report += f"ID: {sid}, Name: {info['name']}, Avg: {avg:.2f}, Performance: {performance}\n"
    return report

def categorize_performance(grades):
    avg = sum(grades) / len(grades)
    if avg >= 90:
        return "Excellent"
    elif avg >= 75:
        return "Good"
    elif avg >= 50:
        return "Average"
    else:
        return "Poor"

def display_all_students(students):
    """Display all student records in a table-like format."""
    if not students:
        print("⚠️ No student records available.")
        return

    print("\n--- All Student Records ---")
    print(f"{'ID':<6}{'Name':<15}{'Age':<6}{'Average':<10}{'Performance':<12}{'Grades'}")
    print("-" * 60)

    for sid, info in students.items():
        grades = info["grades"]
        avg = sum(grades) / len(grades)
        performance = categorize_performance(grades)
        grades_str = ",".join(map(str, grades))
        print(f"{sid:<6}{info['name']:<15}{info['age']:<6}{avg:<10.2f}{performance:<12}{grades_str}")

def menu():
    students = load_data()   # Load from text file at start
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. Delete Student")
        print("3. Update Student")
        print("4. Search Student")
        print("5. Report by Name")
        print("6. Report by Performance")
        print("7. Disply Student Records")
        print("8. Save & Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            sid = int(input("Enter ID: "))
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            grades = parse_grades()
            if grades: #add to rec if only valid
                add_student(students, sid, name, age, grades)

        elif choice == "2":
            sid = int(input("Enter ID to delete: "))
            delete_student(students, sid)

        elif choice == "3":
            sid = int(input("Enter ID to update: "))
            field = input("Enter field (name/age/grades): ")
            value = input("Enter new value: ")
            if field == "age":
                value = int(value)
            elif field == "grades":
                value = list(map(int, value.split()))
            update_student(students, sid, field, value)

        elif choice == "4":
            sid = int(input("Enter ID to search: "))
            search_student(students, sid)

        elif choice == "5":
            print(report_by_name(students))

        elif choice == "6":
            print(report_by_performance(students))

        elif choice == "7":
            display_all_students(students)
        elif choice == "8":
            save_data(students)   # Save to text file before exit
            print("💾 Data saved. Exiting...")
            break

        else:
            print("❌ Invalid choice, try again!")

# Program Begin
menu()
# End Program
