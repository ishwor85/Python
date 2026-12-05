#divisible by 5
def divisible_by_5(number):
    if number%5==0:
        return "Yes"
    else:
        return "No"
number =int(input("Enter a number:"))
print(divisible_by_5(number))