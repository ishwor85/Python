def largest(a,b):
    if a>b:
        return (a, "is largest")
    else:
        return b, "is largest"
a=float(input("Enter the first number: "))
b=float(input("Enter the second number: "))
print(largest(a,b))