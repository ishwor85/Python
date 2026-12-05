#pass and fail
def check_result(marks):
    if marks>=40:
        return "Pass"
    else:
        return"fail"
marks=int(input("Enter your marks:"))
print(check_result(marks))