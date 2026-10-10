def largest(a,b):
    if a>b:
        return  f"{a} is largest"
    else:
        return f"{b} is largest"
a=float(input("Enter the first number: "))
b=float(input("Enter the second number: "))
print(largest(a,b))