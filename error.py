#try and except

try :
    num = int(input("enter the Number :"))
    print(10/num)
except RuntimeError as error :
    print(error)
    #print("Error occured")

print("---------------------------------------------------------------")

try :
    num =int(input("Enter the number:"))
    print(10/num)

except ZeroDivisionError:
    print("Cannot Divide by zero")

except ValueError :
    print("Invalid Input")


print("-----------------------Else Block------------------------")

try :
    num = int(input("Enter the Number:"))
    result = 10 / num 
except ZeroDivisionError:
    print("Division By zero error")

except ValueError :
    print("Invalid input")

else :
    print("Result :", result)


print("--------------------------Finally Block--------------------------")

try :
    file = open("taks.txt")

except FileNotFoundError :
    print("File not Found")

finally:
    print("Program Finished")

#EXAMPLE INCLUDE ALL THE EXCEPTION HANDLING 

# try :
#     a = int(input("Enter first Number: "))
#     b = int(input("Enter Second Number: "))

#     result = a / b

# except ZeroDivisionError as error:
#     print(error)

# except ValueError as error:
#     print(error)

# else: 
#     print("Result:", result)

# finally:
#     print("Execution Completed")


# print("------------------ Raise exception --------------------")

# age = int(input("Enter the Age :"))

# if age < 18 :
#     raise ValueError ("Age Must Be 18 or Above")
# print("Eligible")


print("------------------------- Custom Exception ------------------------")

class InvalidMarksError(Exception):
    pass
marks = int(input("Enter the Marks :"))
if marks > 100 :
    raise InvalidMarksError ("Marks cannot exceed 100")



# try     →  contains risky code
# except  →  handles error
# else    →  runs if no error
# finally →  always executes
# raise   →  manually generate exception
# Custom exceptions are created using classes

# try:
#     file = open("tasks.txt", "r")
#     print(file.read())

# except FileNotFoundError:
#     print("File does not exist")

# finally:
#     print("Done")