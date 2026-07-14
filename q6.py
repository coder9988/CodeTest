# 6. Write a complete program that does all of the following:
# a) Creates a module called student_utils.py 
# with: 
#   •  A function get_grade(avg) that returns grade  using      default argument for pass_mark=40 
#   •  A function calculate_average(*marks) using *args
# 
# b) In the main program, import student_utils and: 
#   •  Accept details for 3 students (name, 3 subject marks) from the user
#   •  Calculate average and grade for each student 
#   •  Use exception handling to catch invalid marks (non-numeric or < 0 or > 100) 

# c) Write the report to a text file 'report.txt' in this format: Name: Priya | Average: 87.33 | Grade: A Name: Raj   | Average: 54.00 | Grade: C 

# d) Also save all student data to a JSON file 'students.json' 

# e) Read back both files and print their contents to the console f) Use readlines() to read 'report.txt' line by line and print each line with its line number 

import json
import student_utils
students = []
for i in range(3):
    print(f"Student {i + 1} details: \n")
    name = input("Name: ")
    while True:
        try:
            marks = []
            for j in range(3):
                mark = int(input(f"Marks for Subject {j + 1}: "))
                if mark < 0 or mark > 100:
                    raise ValueError("Marks must be between 0 and 100.")
                marks.append(mark)
            break
        except ValueError as e:
            print("Invalid input:", e)
    average = student_utils.calculate_average(*marks)
    grade = student_utils.get_grade(40,average)
    student = {
        "Name": name,
        "Marks": marks,
        "Average": average,
        "Grade": grade
    }
    students.append(student)
with open("report.txt", "w") as file:
    for student in students:
        file.write(
            f"Name: {student['Name']} | "
            f"Average: {student['Average']} | "
            f"Grade: {student['Grade']}\n"
        )
with open("students.json", "w") as file:
    json.dump(students, file)

print("\nContents of report.txt\n")
with open("report.txt", "r") as file:
    print(file.read())

print("Contents of students.json\n")

with open("students.json", "r") as file:
    data = json.load(file)
    print(data)

print("\nReading report.txt line by line\n")

with open("report.txt", "r") as file:
    lines = file.readlines()
for line_no, line in enumerate(lines, start=1):
    print(f"Line {line_no}: {line.strip()}")