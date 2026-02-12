# print("start of a program")
# try:
#     num=int(input("enter the number"))
#     r=10/num
#     print(r)
# except:
#     print("zero division error")
# else:
#     print("exeception does not occur")  #execute only when the exeception does not occur
# finally:
#     print("end of program")  # execute always whether the exeception occurs or not
#

#write a program to input a number and find its factorial
     #handle the exception if entered number is integer or not
#import math
# print("factorial of a number")
# try:
#     n=int(input("enter the number"))
#     fact=math.factorial(n)
#     print(fact)
# except:
#     print("number is not integer")
# else:
#     print("entered number is integer")
# finally:
#     print("end of program")
#
#while(1):
# try:
#     n=int(input("enter the number"))
#     fact=math.factorial(n)
#     print(fact)
#     break
# except:
#     print("number is not integer")

#recurrision fn calling another fn
# def f():
#     try:
#         n=int(input("enter the number"))
#         fact=math.factorial(n)
#         print(fact)
#     except:
#         print("number is not integer")
#         f()
# f()
#write a program to read a filename and perform file read
     #handle the exception if file does not exist
# try:
#     n=input("enter the filename")
#     f=open(n,'r')
#     print(f.read())
# except:
#     print("file not exist")
#write a program to input two numbers and perform divison
     #handle both invalid input and divison by zero
# try:
#     n1=int(input("enter the n1"))
#     n2=int(input("enter the n2"))
#     div=n1/n2
#     print(div)
# except ValueError as e:
#     print(e)
#     print(type(e))
#     #print("value error")
#
# except ZeroDivisionError:
#     print("zero divison error")
# except Exception as e:
#     print(e)
#     print(type(e))
#     #print("error")




