P = float(input("Enter Principal loan amount\n"))
R = float(input("Enter rate of interest\n"))
T = float(input("Enter tenure\n"))

SI = (P*R*T)/100

A = SI+P

print("Principal amount:", P,"\n","Total Amount Payable:",A,"\n","Rate of interest",R,"\n")

