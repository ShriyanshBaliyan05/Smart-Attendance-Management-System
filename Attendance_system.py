import csv
from datetime import date
import os

def add_student():
    name = input("Enter Student's Name: ").strip()
    roll = int(input("Enter Student's University Roll No.: "))
    branch = input("Enter Student's Branch: ").strip()

    file_exists = os.path.exists("student_record.csv")

    with open("student_record.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize("student_record.csv") == 0:
            writer.writerow(["Roll No.", "Name", "Branch"])

        writer.writerow([roll, name, branch])

    print("🎉 Student Added Successfully !!")


def mark_student_roll(roll, status):
    today = date.today()

    try:
        with open("student_record.csv", "r", newline="") as file:
            reader = csv.reader(file)
            header_skipped = False

            for row in reader:
                if not header_skipped:
                    header_skipped = True
                    continue

                if len(row) < 3:
                    continue

                if row[0].strip() == str(roll).strip():
                    if os.path.exists("attendance.csv"):
                        with open("attendance.csv", "r", newline="") as check_file:
                            check_reader = csv.DictReader(check_file)
                            for record in check_reader:
                                if record["Roll No."].strip() == row[0].strip() and record["Date"].strip() == str(today):
                                    print("Attendance marked for today !!")
                                    return

                    att_file_exists = os.path.exists("attendance.csv")

                    with open("attendance.csv", "a", newline="") as att_file:
                        writer = csv.writer(att_file)
                        
                        if not att_file_exists or os.path.getsize("attendance.csv") == 0:
                            writer.writerow(["Roll No.", "Name", "Branch", "Date", "Status"])

                        writer.writerow([row[0].strip(), row[1].strip(), row[2].strip(), today, status])

                        print("Attendance Marked !!")
                        return
        print("Student not found !!")
    except FileNotFoundError:
        print("No student records found! Please add a student first.")


def mark_student_name(name, status):
    today = date.today()

    try:
        with open("student_record.csv", "r", newline="") as file:
            reader = csv.reader(file)
            header_skipped = False

            for row in reader:
                if not header_skipped:
                    header_skipped = True
                    continue

                if len(row) < 3:
                    continue

                if row[1].strip().lower() == name.strip().lower():
                    if os.path.exists("attendance.csv"):
                        with open("attendance.csv", "r", newline="") as check_file:
                            check_reader = csv.DictReader(check_file)
                            for record in check_reader:
                                if record["Roll No."].strip() == row[0].strip() and record["Date"].strip() == str(today):
                                    print("Attendance marked for today !!")
                                    return

                    att_file_exists = os.path.exists("attendance.csv")

                    with open("attendance.csv", "a", newline="") as att_file:
                        writer = csv.writer(att_file)
                        
                        if not att_file_exists or os.path.getsize("attendance.csv") == 0:
                            writer.writerow(["Roll No.", "Name", "Branch", "Date", "Status"])

                        writer.writerow([row[0].strip(), row[1].strip(), row[2].strip(), today, status])

                        print("Attendance Marked !!")
                        return
        print("Student not found !!")
    except FileNotFoundError:
        print("No student records found! Please add a student first.")


def view_attendance():
    try:
        with open("attendance.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            print("\n📋 ATTENDANCE RECORDS")
            print("-" * 80)
            print(f"{'Roll No.':<12} {'Name':<20} {'Branch':<12} {'Date':<15} {'Status':<10}")
            print("-" * 80)

            for row in reader:
                print(
                    f"{row['Roll No.']:<12} "
                    f"{row['Name']:<20} "
                    f"{row['Branch']:<12} "
                    f"{row['Date']:<15} "
                    f"{row['Status']:<10}"
                )
            print("-" * 80)
    except FileNotFoundError:
        print("No attendance records found yet!")


def attendance_report():
    total_classes = {}
    student_attendance = {}

    try:
        with open("attendance.csv", "r", newline="") as file:
            reader = csv.reader(file)
            header_skipped = False

            for row in reader:
                if not header_skipped:
                    header_skipped = True
                    continue

                if len(row) < 5:
                    continue

                roll = row[0]
                name = row[1]
                status = row[4]

                if roll not in student_attendance:
                    student_attendance[roll] = {
                        "name": name,
                        "present": 0
                    }
                    total_classes[roll] = 0

                total_classes[roll] += 1

                if status.lower().strip() == "present":
                    student_attendance[roll]["present"] += 1

        print("\n📊 ATTENDANCE REPORT")
        print("-" * 50)

        for roll, data in student_attendance.items():
            total = total_classes[roll]
            percentage = (data["present"] / total * 100) if total > 0 else 0

            print(f"Roll No : {roll}")
            print(f"Name    : {data['name']}")
            print(f"Present : {data['present']} out of {total}")
            print(f"Percentage : {percentage:.2f}%")
            print("-" * 50)
    except FileNotFoundError:
        print("No attendance records found to generate a report!")

while True:
    print("\n📋 SMART ATTENDANCE MANAGEMENT SYSTEM \n")

    print("Press 1  ➕ Add Student")
    print("Press 2  ✅ Mark Attendance by Roll No.")
    print("Press 3  👤 Mark Attendance by Name")
    print("Press 4  📅 View Attendance Records")
    print("Press 5  📊 Attendance Report")
    print("Press 6  🚪 Exit")
    
    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()

        elif choice == 2:
            roll = int(input("Enter Roll No.: "))
            status = str(input("Enter Status of Student (Present/Absent): "))
            mark_student_roll(roll, status)
        
        elif choice == 3:
            name = str(input("Enter Student's Name: "))
            status1 = str(input("Enter Status of Student (Present/Absent): "))
            mark_student_name(name, status1)

        elif choice == 4:
            view_attendance()

        elif choice == 5:
            attendance_report()

        elif choice == 6:
            print("\n📋 Attendance records saved successfully.\nExiting the Smart Attendance System.\nGoodbye!")
            break

        else:
            print("Invalid Choice Entered !!\nPlease Enter another Choice...")
    
    except ValueError:
        print("Invalid input! Please enter a number...")