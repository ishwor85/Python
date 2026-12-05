#BMI calculator
def calculate_bmi(weight, height):
    bmi = weight / (height * height)

    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (m): "))

print("BMI Category:", calculate_bmi(weight, height))