uw = 18.5
hl = 18.5
hh = 24.9
ol = 25.0
oh = 29.9
o = 30.0

h = float(input("Enter Height in cm\n"))
h_meter = h/100
w = float(input("Enter weight in kg \n"))

BMI = round((w)/(h_meter**2))

# print(BMI)

if BMI<uw:
    print("You are underweight\n","BMI is",BMI)
elif hl<=BMI<=hh:
    print("You are healthy\n","BMI is", BMI)
elif ol<=BMI<=oh:
    print("You are overweight\n","BMI is", BMI)
elif BMI>o:
    print("You ate obese\n","BMI is", BMI)
else:
    print("Thank you")





