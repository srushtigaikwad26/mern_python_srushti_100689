num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
max=0
if num1>num2:
    max=num1
    print(f"num1 is maximum={max}")
elif num1==num2:
    print("Both numbers are equal")
else:
    max=num2
    print(f"num2 is maximum={max}")
    