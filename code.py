# =====================================================
# CampusPulse - Student Productivity Dashboard
# Console Edition
# =====================================================
# Features:
# 1. Dashboard
# 2. Attendance Tracker
# 3. Marks and Grades
# 4. Assignment Manager
# 5. Study Task Manager
# 6. Motivational Quotes
# 7. CSV File Storage
#
# Python concepts:
# Input, Output, Conditions, Loops, Functions,
# Lists, Tuples, Dictionaries, Sets, File Handling
# =====================================================

# ---------- CONSTANTS (TUPLE) ----------

QUOTES = (
    "Success comes from consistent effort!",
    "Small steps lead to big achievements!",
    "Never stop learning!",
    "Your future depends on what you do today!",
    "Work hard and make yourself proud!"
)

# ---------- DATA STORAGE ----------

attendance = []
marks = []
assignments = []
tasks = []

# ---------- FILE FUNCTIONS ----------

def save(filename, rows):
    try:
        with open(filename + ".csv", "w") as file:
            for row in rows:
                file.write(",".join(str(x) for x in row) + "\n")
    except:
        print("Unable to save data.")

def load(filename):
    rows = []
    try:
        with open(filename + ".csv", "r") as file:
            for line in file:
                rows.append(line.strip().split(","))
    except:
        pass
    return rows

# ---------- LOAD SAVED DATA ----------

attendance = load("attendance")
marks = load("marks")
assignments = load("assignments")
tasks = load("tasks")

# ---------- INPUT VALIDATION ----------

def ask_number(message, minimum, maximum):
    while True:
        try:
            number = float(input(message))
            if minimum <= number <= maximum:
                return number
            print("Enter a number between", minimum, "and", maximum)
        except ValueError:
            print("Please enter a valid number.")

# ---------- GRADE CALCULATION ----------

def get_grade(score):
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"

# ---------- ATTENDANCE CALCULATION ----------

def attendance_percentage():
    if not attendance:
        return 0

    total = len(attendance)
    present = attendance.count("Present")

    return (present / total) * 100

# ---------- MARKS CALCULATION ----------

def average_marks():
    if not marks:
        return 0

    total = sum(float(row[1]) for row in marks)
    return total / len(marks)

# ---------- UNIQUE SUBJECTS (SET) ----------

def get_unique_subjects():
    subjects = set()

    for row in marks:
        subjects.add(row[0])

    return subjects

# ---------- DASHBOARD ----------

def dashboard():
    print("\n" + "=" * 45)
    print("             CAMPUSPULSE DASHBOARD")
    print("=" * 45)

    print("Total Classes       :", len(attendance))
    print("Attendance          :", round(attendance_percentage(), 2), "%")
    print("Subjects Recorded   :", len(get_unique_subjects()))
    print("Average Marks       :", round(average_marks(), 2))
    print("Assignments         :", len(assignments))
    print("Study Tasks         :", len(tasks))

    print("-" * 45)
    print("Motivation:", QUOTES[0])
    print("=" * 45)

# ---------- ATTENDANCE MANAGER ----------

def attendance_menu():
    while True:
        print("\n----- ATTENDANCE TRACKER -----")
        print("1. Mark Present")
        print("2. Mark Absent")
        print("3. View Attendance")
        print("4. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            attendance.append("Present")
            save("attendance", [[x] for x in attendance])
            print("Attendance marked Present!")

        elif choice == "2":
            attendance.append("Absent")
            save("attendance", [[x] for x in attendance])
            print("Attendance marked Absent!")

        elif choice == "3":
            if not attendance:
                print("No attendance records found.")
            else:
                for i, status in enumerate(attendance, 1):
                    print(i, ".", status)

                print("Attendance Percentage:",
                      round(attendance_percentage(), 2), "%")

        elif choice == "4":
            break

        else:
            print("Invalid choice!")

# ---------- MARKS MANAGER ----------

def marks_menu():
    while True:
        print("\n----- MARKS AND GRADES -----")
        print("1. Add Marks")
        print("2. View Marks")
        print("3. View Average")
        print("4. View Unique Subjects")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            subject = input("Subject name: ").strip().title()

            if not subject:
                print("Subject name cannot be empty.")
                continue

            score = ask_number("Score (0-100): ", 0, 100)

            marks.append([subject, str(score)])
            save("marks", marks)

            print("Marks Saved!")

        elif choice == "2":
            if not marks:
                print("No marks available.")
            else:
                for row in marks:
                    score = float(row[1])
                    print(row[0], ":", score,
                          "| Grade:", get_grade(score))

        elif choice == "3":
            print("Average Marks:", round(average_marks(), 2))

        elif choice == "4":
            subjects = get_unique_subjects()
            print("Unique Subjects:", subjects)

        elif choice == "5":
            break

        else:
            print("Invalid choice!")

# ---------- ASSIGNMENT MANAGER ----------

def assignment_menu():
    while True:
        print("\n----- ASSIGNMENT MANAGER -----")
        print("1. Add Assignment")
        print("2. View Assignments")
        print("3. Mark Assignment Completed")
        print("4. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Assignment name: ").strip()

            if not name:
                print("Name cannot be empty.")
                continue

            assignments.append([name, "Pending"])
            save("assignments", assignments)

            print("Assignment Added!")

        elif choice == "2":
            if not assignments:
                print("No assignments found.")
            else:
                for i, item in enumerate(assignments, 1):
                    print(i, ".", item[0], "-", item[1])

        elif choice == "3":
            if not assignments:
                print("No assignments available.")
                continue

            for i, item in enumerate(assignments, 1):
                print(i, ".", item[0], "-", item[1])

            number = ask_number("Enter assignment number: ",
                                1, len(assignments))

            assignments[int(number) - 1][1] = "Completed"
            save("assignments", assignments)

            print("Assignment Completed!")

        elif choice == "4":
            break

        else:
            print("Invalid choice!")

# ---------- STUDY TASK MANAGER ----------

def task_menu():
    while True:
        print("\n----- STUDY TASK MANAGER -----")
        print("1. Add Study Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            task = input("Enter study task: ").strip()

            if not task:
                print("Task cannot be empty.")
                continue

            tasks.append([task, "Pending"])
            save("tasks", tasks)

            print("Study Task Added!")

        elif choice == "2":
            if not tasks:
                print("No study tasks found.")
            else:
                for i, item in enumerate(tasks, 1):
                    print(i, ".", item[0], "-", item[1])

        elif choice == "3":
            if not tasks:
                print("No tasks available.")
                continue

            for i, item in enumerate(tasks, 1):
                print(i, ".", item[0], "-", item[1])

            number = ask_number("Enter task number: ",
                                1, len(tasks))

            tasks[int(number) - 1][1] = "Completed"
            save("tasks", tasks)

            print("Task Completed!")

        elif choice == "4":
            break

        else:
            print("Invalid choice!")

# ---------- MAIN PROGRAM ----------

def main():
    while True:
        print("\n")
        print("*" * 45)
        print("       WELCOME TO CAMPUSPULSE")
        print("  STUDENT PRODUCTIVITY DASHBOARD")
        print("*" * 45)

        print("1. Dashboard")
        print("2. Attendance Tracker")
        print("3. Marks and Grades")
        print("4. Assignment Manager")
        print("5. Study Task Manager")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            dashboard()

        elif choice == "2":
            attendance_menu()

        elif choice == "3":
            marks_menu()

        elif choice == "4":
            assignment_menu()

        elif choice == "5":
            task_menu()

        elif choice == "6":
            print("\nThank you for using CampusPulse!")
            print("Keep learning and keep growing!")
            break

        else:
            print("Invalid choice! Try again.")

# ---------- PROGRAM START ----------

if __name__ == "__main__":
    main()