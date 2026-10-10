def get_grade(marks):
    if marks>=80 and marks<=100:
        return "A"
    elif marks<=79 and marks>=60:
        return "B"
    elif marks>=40 and marks<=59:
        return "C"
    elif marks<40:
        return "Fail"
    else:
        return "hahahahahahaha"
marks=float(input("Enter your marks: "))
print(get_grade(marks))