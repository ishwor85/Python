#number category
def number_category(number):
    if number>0 and number%2 == 0:
        return "Postive even"
    elif number>0 and number%2 != 0:
        return "Positive odd"
    elif number<0 and number%2 == 0:
        return "Negative even"
    elif number<0 and number%2 != 0:
        return "Negative odd"
    else:
        return "Zero"
number=int(input("Enter a number:"))
print(number_category(number))    