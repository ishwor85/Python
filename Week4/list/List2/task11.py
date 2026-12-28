# Question 11 - First and Last Item Function

def display_first_last(items):
    return items[0], items[-1]


foods = ["Momo", "Pizza", "Burger", "Chowmein"]

first, last = display_first_last(foods)
print("First item:", first)
print("Last item:", last)
