# Question 18 - Student Result Using a List

def student_result(name, marks):
    print("Student Name:", name)
    print("Marks:", marks)

    total = marks[0] + marks[1] + marks[2]
    print("Total:", total)

    average = total / 3
    print("Average: {:.2f}".format(average))

    if average >= 40:
        print("Result: Pass")
    else:
        print("Result: Fail")


student_result("Sita", [70, 65, 80])
