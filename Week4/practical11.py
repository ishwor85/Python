#Grade and result
def student_result(marks):
    if marks<=100 and marks>=80:
                return "A"
    elif marks>=50 and marks<=59:
                return "D"
    elif marks>=60 and marks<=69:
            return "C"
    elif marks>=70 and marks<=79:
            return "B"
    elif marks<50:
        return "F"
def student_r(marks):
        if marks<40:
                return "Fail"
        else:
                return "Pass"
      
marks=int(input("Enter your marks:"))
print("Grade:", student_result(marks))
print("Result:", student_r(marks))
            