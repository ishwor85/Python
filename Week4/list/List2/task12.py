# Question 12 - Add and Return

def add_course(courses, course):
    courses.append(course)
    return courses


courses = ["Python", "HTML", "CSS"]

result = add_course(courses, "JavaScript")
print("Returned list:", result)
