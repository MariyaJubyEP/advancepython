# class Parent:
#     def m1(self):
#         print("Method1 in parent class")
#     def m2(self):
#         print("Method2 in parent class")
# class Child(Parent):
#     def m3(self):
#         print("Method3 in child class")
# p1=Parent()
# p1.m1()
# p1.m2()
# c1=Child()
# c1.m1()
# c1.m2()
# c1.m3()

#using super() for extra adding code in child class
# class Parent:
#     def m1(self):
#         print("Method1 in parent class")
#     # def m2(self):
#     #     print("Method2 in parent class")
# class Child(Parent):
#     def m1(self):
#         super().m1()   #here super() is not given then we cannot access the data in m1
#         print("adding extra functionality")
#     # def m3(self):
#     #     print("Method3 in child class")
# # p1=Parent()
# # p1.m1()
# # p1.m2()
# c1=Child()
# c1.m1()
# # c1.m2()
# # c1.m3()

# class Person():
#     def __init__ (self):
#         self.name=input("enter the name")
#         self.age=int(input("enter the age"))
#         self.phone=int(input("enter the phone number"))
#     def show(self):
#         print(self.name,self.age,self.phone)
# class Student(Person):
#     def __init__ (self):
#         super().__init__()
#         self.rollno=int(input("enter the rollno"))
#         self.course=input("enter the course")
#     def show(self):
#         super().show()
#         print(self.rollno,self.course)
# s=Student()
# s.show()

#single level inheritance
class Company():
    def __init__(self):
        self.companyname=input("enter the company name")
    def show_company(self):
        print(self.companyname)
class Employee(Company):
    def __init__(self):
        super().__init__()
        self.employeeid=int(input("enter the id"))
        self.empname=input("enter the employee name")
        self.salary=int(input("enter the salary"))
        self.designation=input("enter the designation")
    def get_salary(self):
        print(self.salary)
e=Employee()
e.show_company()
e.get_salary()