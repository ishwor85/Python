# Question 20 - Mini Student Management System

def add_student(students, name):
    students.append(name)


def remove_student(students, name):
    students.remove(name)


def show_students(students):
    print("Students:", students)


def student_count(students):
    return len(students)


students = ["Ram", "Sita", "Hari"]

add_student(students, "Gita")
add_student(students, "Amit")
remove_student(students, "Sita")

show_students(students)
print("Total Students:", student_count(students))
