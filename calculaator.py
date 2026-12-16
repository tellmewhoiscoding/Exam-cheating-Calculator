import random
import math

print("rn, means random number.")

while True:
    num1 = float(await input("what number do you want your first value to be: "))
    num2 = float(await input("what number do you want your second value to be: "))
    oporater = str(await input("what do you want your operator:-, /, +, *, <, >, %, ^, rn, sqrt, log, mod, cos, abs, floor, ceiling, sin, tan \n asin, atan, acos,In, digits of pie:  ")).lower().strip()
    if oporater == "<":
        print(num1 < num2)
    elif oporater == "digits of pie":
        print("the digits are: 3.1415926535897932384626433832795")
    elif oporater == ">":
        print(num1 > num2)
    elif oporater == "rn":
        print(random.randint(int(num1), int(num2)))
    elif oporater == "sqrt":
        print(math.sqrt(num1))
    elif oporater == "%" or oporater == "mod":  
        remainder = num1 % num2
        print("the remainder is ", remainder)
    elif oporater == "^":
        print((num1) ** (num2))
    elif oporater == "+":
        print(num1 + num2)
    elif oporater == "-":
        print(num1 - num2)
    elif oporater == "*":
        print(num1 * num2)
    elif oporater == "/":
        print(num1 / num2)
    elif oporater == "log":
        print(math.log10(num1))
    elif oporater == "in":
        print(math.log(num1))
    elif oporater == "cos":
        print(math.cos(math.radians(num1)))
    elif oporater == "abs":
        print(abs(num1))
    elif oporater == "floor":
        print(math.floor(num1))
    elif oporater == "ceiling":
        print(math.ceil(num1))
    elif oporater == "sin":
        print(math.sin(math.radians(num1)))
    elif oporater == "tan":
        print(math.tan(math.radians(num1)))
    elif oporater == "asin":
        print(math.degrees(math.asin(num1)))
    elif oporater == "acos":
        print(math.degrees(math.acos(num1)))
    elif oporater == "atan":
        print(math.degrees(math.atan(num1)))
    else:
        print("that was not an answer.")

    while True:
        answer = str(await input("do you want to continue: yes | y, no | n: ")).lower().strip()
        if answer == "yes" or answer == "y":
            print("alright")
            break
        elif answer == "no" or answer == "n":
            print("thanks for using")
            exit()
        else:
            print("please enter yes or y and,  no or n.")
