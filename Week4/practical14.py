#function calling other function
def calculate_total(a, b, c):
    total=a+b+c
    return total
def calculate_average(total):
    average=total/3
    return average
a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
c=int(input("Enter the third number:"))
total=calculate_total(a,b,c)
print("Total is", total)
print("Average is", calculate_average(total))
