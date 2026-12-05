#Grade calculator
def get_grade(marks):
    if marks<=100 and marks>=80:
            return "a"
    elif marks>=50 and marks<=59:
            return "D"
    elif marks>=60 and marks<=69:
            return "C"
    elif marks>=70 and marks<=79:
        return "B"
    else:
            return "F"
marks=int(input("Enter your marks:"))
print(get_grade(marks))
        