'''
try:
    number=int(input("enter a number: "))
    print("the number you entered is", number)
except ValueError as ex:
    print("Exception:",ex)
'''

try: 
    num1=int(input("enter a number: "))
    num2=int(input("enter another number: "))
    result= num1/num2
    print("result is", result)
    print("result is", result1)

except ZeroDivisionError:
    print("division by zero isn't allowed.")
except ValueError:
    print("please enter a numerical value.")
except NameError as ex:
    print("the exception is",ex)

except:
    print("some error occured.")
finally:
    print("i will execute no matter what occurs.")