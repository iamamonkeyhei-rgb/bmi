#bmi
h = float(input("Enter height:\n"))
w = float(input("Enter weight:\n"))

bmi = w/(h**2)
print("Your BMI is: ", bmi)

if (bmi <= 18.4):
    print("Underweight")
elif (bmi <= 24.9):
    print("Healthy")
elif (bmi <= 29.9):
    print("Overweight")
elif (bmi <= 34.9):
    print("Severely Overweight")
elif (bmi <= 39.9):
    print("Obese")
else:
    print("Severely Obese")
