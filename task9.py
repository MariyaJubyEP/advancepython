#write a program to read the contents from the file and reverse the contents
# f=open('q.txt','r')
# s=f.read()
# print("\nReversed Content:\n", s[::-1])


#write a program to check whether  the entered number is valid mobile no or not
# def is_valid_mobile(number):
#     if number.isdigit() and len(number) == 10 and number[0] in ['6', '7', '8', '9']:
#         return True
#     else:
#         return False
# num = input("Enter a mobile number: ")
# if is_valid_mobile(num):
#     print("Valid Mobile Number")
# else:
#     print("Invalid Mobile Number")


#write a program to create classes category and product
#category class,categoray name,show_info()
#product,categoryname,product name,price,quality,showinfo()totalprice()
# class Category():
#     def __init__(self):
#         self.categoryname=input("enter the category name")
#     def show_info(self):
#         print("category name",self.categoryname)
# class Product(Category):
#     def __init__(self):
#         super().__init__()
#         self.productname=input("enter the product name")
#         self.price=int(input("enter the price"))
#         self.quantity=int(input("enter the quantity"))
#     def showinfo(self):
#         super().show_info()
#         print("product name:",self.productname)
#         print("product price:",self.price)
#         print("quantity:",self.quantity)
#     def totalprice(self):
#         print("total price :",self.price*self.quantity)
# p=Product()
# p.showinfo()
# p.totalprice()

#create an abstract class
# from abc import ABC,abstractmethod
# class Employee(ABC):
#     @abstractmethod
#     def calculate_salary(self):
#         pass
# class FixedSalaryEmployee(Employee):
#     def __init__(self):
#         self.name=input("enter the name")
#         self.monthly_salary=input("enter the monthly salary")
#     def calculate_salary(self):
#         print("fixed salary",self.monthly_salary)
# class HourlySalaryEmployee(Employee):
#     def __init__(self):
#         self.name=input("enter the name")
#         self.hours_worked=int(input("enter the hours worked"))
#         self.hourly_rate=int(input("enter the hours rate"))
#     def calculate_salary(self):
#         print("hourly salary",self.hours_worked * self.hourly_rate)
# f=FixedSalaryEmployee()
# f.calculate_salary()
# h=HourlySalaryEmployee()
# h.calculate_salary()

