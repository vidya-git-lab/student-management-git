print("STUDENT DIRECTORY")

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    usn = input("Enter USN: ")
    branch = input("Enter branch: ")

    students.append([name, usn, branch])

print("\nStudent Details")

for s in students:
    print("Name:", s[0])
    print("USN:", s[1])
    print("Branch:", s[2])
