# student total result
def calculate_total(python, web, database):
    total = python + web + database
    return total
def calculate_average(total):
    average = total / 3
    return average
def calculate_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"
def check_result(average):
    if average >= 40:
        return "Pass"
    else:
        return "Fail"
name = input("Enter Student Name: ")

python = int(input("Enter Python Marks: "))
web = int(input("Enter Web Marks: "))
database = int(input("Enter Database Marks: "))

total = calculate_total(python, web, database)
average = calculate_average(total)
grade = calculate_grade(average)
result = check_result(average)
print("Student Name:", name)
print("Total:", total)
print("Average:", average)
print("Grade:", grade)
print("Result:", result)