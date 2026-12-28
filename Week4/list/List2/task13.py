# Question 13 - Insert and Remove Function

def modify_subjects(subjects):
    subjects.insert(1, "Science") 
    subjects.remove("English")      
    return subjects             


subjects = ["Math", "English", "Computer"]

result = modify_subjects(subjects)
print("Returned list:", result)
