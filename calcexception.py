try :
    num1 = float(input("Enter the Number 1:"))
    op = input("Enter the operator (+, -, *, /):")
    num2 = float(input("Enter the Number num2:"))

    if  op == "+":
        print("Result:", num1 + num2 )
 
    elif op == "-":
        print("Result:", num1 - num2)

    elif op == "*":
        print("Result:", num1 * num2)

    elif op == "/":
        print("Result:", num1/num2)

    else:
        print("invalid operator")

except ValueError  :
    print("Invalid Input Enter Numbers Only!!")

except ZeroDivisionError as errorr :
    print(errorr)
 
finally:
    print("Calculator Ended ")