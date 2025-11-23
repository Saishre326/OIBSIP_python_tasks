# Simple BMI Calculator

# Taking user input
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

# BMI formula
bmi = weight / (height ** 2)

print(f"\nYour BMI is: {bmi:.2f}")

# BMI categories
if bmi < 18.5:
    print("You are Underweight.")
elif 18.5 <= bmi < 24.9:
    print("You are Normal weight.")
elif 25 <= bmi < 29.9:
    print("You are Overweight.")
else:
    print("You are Obese.")


