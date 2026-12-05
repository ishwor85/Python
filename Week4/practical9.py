#age category
def age_category(age):
    if age<13:
        return "Child"
    elif age>13 and age<19:
        return "Teenager"
    elif age>20 and age<59:
        return "adult"
    else:
        return "Senior citizen"
age=int(input("Enter your age:"))
print(age_category(age))
    