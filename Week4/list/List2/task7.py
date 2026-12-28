# Question 7 - Marks Update

def update_mark(marks, index, new_mark):
    marks[index] = new_mark
    return marks


marks = [60, 75, 82, 68, 90]

updated = update_mark(marks, 3, 78)
print("Final list:", updated)
