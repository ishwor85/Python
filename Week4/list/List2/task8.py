# Question 8 - Remove and Add

def modify_numbers(numbers):
    numbers.pop(1)       
    numbers.append(60)  
    return numbers      


numbers = [10, 20, 30, 40, 50]

result = modify_numbers(numbers)
print("Final list:", result)
