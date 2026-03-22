# calculate the body mass index (BMI)
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi
#get the user input for weight and height
weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height : "))
if height>100:
    height = height / 100
elif height>2:
    height = height*0.3048
print("Your BMI is: ", f"{calculate_bmi(weight, height):.2f}")
# determine the BMI category
bmi=calculate_bmi(weight, height)
if bmi>30:
    print("You are obese.")
elif bmi>25:
    print("You are overweight.")
elif bmi>18.5:
    print("You are normal weight.")
else:
    print("You are underweight.")