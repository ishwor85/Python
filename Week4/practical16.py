#Salary calculator
def calculate_salary(basic_salary):
    if basic_salary < 30000:
        allowance = basic_salary * 0.10
    elif basic_salary <= 50000:
        allowance = basic_salary * 0.15
    else:
        allowance = basic_salary * 0.20

    final_salary = basic_salary + allowance
    return final_salary


salary = float(input("Enter basic salary: "))

print("Final Salary:", calculate_salary(salary))