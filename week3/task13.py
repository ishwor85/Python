def is_adult(age):
    if age>=18:
        return "Adult"
    else:
        return "Minor"
age=int(input("Enter your age: "))
print(is_adult(age))
        