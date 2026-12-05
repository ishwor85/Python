#simple calculator
def calculator(a, b, operator):
    if operator == "+":
        result=a+b
        return result
    elif operator == "-":
        result=a-b
        return result
    elif operator == "*":
        result=a*b
        return result
    else:
        result=a/b
        return result
a=int(input("Enter a number:")) 
operator=input("Choose a operator (+,-,*,/):")
b=int(input("Enter 2nd number:"))
print(calculator(a, b, operator))

