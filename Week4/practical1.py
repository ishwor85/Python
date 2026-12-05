#total and average
m1=float(input("Enter marks of 1st subject:"))
m2=float(input("Enter marks of 2nd subject:"))
m3=float(input("Enter marks of 3rd subject:"))
def calculate_result(m1,m2,m3):
    total=m1+m2+m3
    average=total/3
    return total, average
total, average = calculate_result(m1,m2,m3)
print("Total marks:", total)
print("Average mrks:", average)

