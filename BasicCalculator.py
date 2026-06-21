import random

Number1 = int(input("Choose Number1: "))
Number2 = int(input("Choose Number2: "))

Equation = input("Choose Equation Type: ")

if Equation == "+":
    Result = Number1 + Number2

elif Equation == "-":
    Result = Number1 - Number2

elif Equation == "*":
    Result = Number1 * Number2

elif Equation == "/":
    if Number2 == 0:
        print("You can't divide by zero")
        Result = None
    else: Result = Number1 / Number2

if Result is not None:
    print(Result)