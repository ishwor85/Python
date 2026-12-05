#largest of three
def largest(a,b,c):
    if a>b and a>c:
        return f"{a} is largest"
    elif b>a and b>c:
        return f"{b} is largest"
    else:
        return f"{c} is largest"
a=int(input("Enter 1st number:"))
b=int(input("Enter 2nd number:"))
c=int(input("Enter 3rd number:"))
print(largest(a,b,c))