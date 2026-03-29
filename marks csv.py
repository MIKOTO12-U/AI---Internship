import csv
import os

folder_path = os.path.dirname(os.path.abspath(__file__))

student_file = os.path.join(folder_path, "student_marks.csv")
passed_file = os.path.join(folder_path, "passed_students.csv")

rows = [
    ["Student Name", "Marks", "Subject"],
    ["Aarav Sharma", 68, "Mathematics"],
    ["Bella Jones", 74, "English"],
    ["Charlie Brown", 59, "Science"],
    ["Diya Patel", 82, "History"],
    ["Ethan Wilson", 71, "Mathematics"],
    ["Fatima Khan", 65, "Biology"],
    ["Grace Lee", 77, "English"],
    ["Harry Smith", 48, "Chemistry"],
    ["Ishaan Gupta", 91, "Physics"],
    ["Julia Martin", 69, "History"],
    ["Kabir Singh", 73, "Computer Science"],
    ["Lily Evans", 56, "Geography"],
    ["Mia Taylor", 88, "Economics"],
    ["Noah Clark", 70, "Biology"],
    ["Olivia White", 79, "Art"],
]

# Write main CSV file
with open(student_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

# Students who scored more than 70
passed_rows = [rows[0]] + [row for row in rows[1:] if row[1] > 70]

# Write passed students CSV file
with open(passed_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(passed_rows)

# Show passed students in terminal
print("Students who scored more than 70:")
for row in passed_rows[1:]:
    print(f"Name: {row[0]}, Marks: {row[1]}, Subject: {row[2]}")

print("\nFiles saved in:", folder_path)