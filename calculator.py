print("Simple Calculator\n")
print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4. Division")
print("5.Exit")

while True:
    choice = int(input("Enter any choice from 1-5 :\n"))
    if choice == 5:
        print("Exiting the program ....")
        break


    a = float(input("Enter first number\n"))
    b = float(input("Enter second number\n"))

    if choice == 1:
        print("Result = " ,a + b)
    elif choice == 2 :
        print("Result :" , a-b)
    elif choice == 3 :
        print("Result :" , a*b)
    elif choice == 4:
        if b!=0:
             print("Result :" , a/b)
        else:
            print("Division by zero is not allowed")
    else:
        print("Invalid choice , plzz enter number between 1 and 5")


