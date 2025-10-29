print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")

while True:

    choice = input("Enter any choice from 1-4 or Type EXIT to exit the program : ")


    if  choice.lower() == "exit":
        print("Exit")
        break

    choice = int(choice)

    
    if choice == 1:
        
        a = float(input("Enter First Number\n"))
        b = float(input("Enter Second Number\n"))
        print("Result : ",a+b)

    elif choice == 2:
        a = float(input("Enter First Number\n"))
        b = float(input("Enter Second Number\n"))
        print("Result : ",a-b)

    elif choice == 3:
        a = float(input("Enter First Number\n"))
        b = float(input("Enter Second Number\n"))
        print("Result : ",a*b)



    elif choice == 4 :
        if b!=0:
            a = float(input("Enter First Number\n"))
            b = float(input("Enter Second Number\n"))
            print("Result : ",a/b)

        else:
            print("Division with 0 is not allower")
    
    else:
        print("Invalid choice , plzz try again")

