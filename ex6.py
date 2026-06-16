students = {"Rahul", "Aman", "Priya", "Rahul", "Neha", "Aman"}

print("Set =", students)

students.add("Riya")

print("Updated Set =", students)



marks = {
    "Rahul": 85,
    "Aman": 78,
    "Priya": 92,
    "Neha": 88
}


print(marks)

name = input("Enter student name : ")

if name in marks:
    print("Marks =", marks[name])
else:
    print("Student not found")