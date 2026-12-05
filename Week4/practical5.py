#smalllest of three
def smallest(a,b,c):
    if a<b and a<c:
        return f"{a} is smallest"
    elif b<a and b<c:
        return f"{b} is smallest"
    else:
        return f"{c} is smallest"
a=int(input("Enter 1st number:"))
b=int(input("Enter 2nd number:"))
c=int(input("Enter 3rd number:"))
print(smallest(a,b,c))