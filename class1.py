# class Person():
#     def __init__(self,n,a): #init is a constructor method used to create and intialize
#                             #object
#         self.name=n
#         self.age=a
#     def show_details(self):   #self is used to reference the current object
#         print(self.name,self.age)
# p1=Person('amal',23)    #it will automatically calls __init() inside person class
# p1.show_details()             #passing the reference of current object p1 and display p1
# p2=Person('athul',24)
# p2.show_details()

# class Person():
#     def __init__(self): #init is a constructor method used to create and intialize
#                             #object
#         self.name=input("enter the name")
#         self.age=int(input("enter the age"))
#     def show_details(self):   #self is used to reference the current object
#         print(self.name,self.age)
# p1=Person()    #it will automatically calls __init() inside person class
# p1.show_details()             #passing the reference of current object p1 and display p1
# p2=Person()
# p2.show_details()

# # to acces the object outside the class
# objectname.atributename
# #to acces the object methods outside the cls
# objectname.methodname()

#create a class named student with attributes name,rollno,subject1,subject2,subject3
#and methods show_details() and aggregate()
# class Student():
#     def __init__(self):
#         self.name=input("enter the name")
#         self.rollno=int(input("enter the roll"))
#         self.subject1=int(input("enter the mark of subject1"))
#         self.subject2 = int(input("enter the mark of subject2"))
#         self.subject3 = int(input("enter the mark of subject3"))
#     def show_details(self):
#         print("name:",self.name,"rollno:",self.rollno,"mark1:",self.subject1,"mark2:",self.subject2,"mark3:",self.subject3)
#     def aggregate(self):
#         total=self.subject1+self.subject2+self.subject3
#         print((total/150)*100)
# s1=Student()
# s1.show_details()
# s1.aggregate()
# s2=Student()
# s2.show_details()
# s2.aggregate()

#create class named circle with attributes radius() and methods calc_area(), calc_peri()
# class Circle():
#     def __init__(self):
#         self.radius=int(input("enter the radius"))
#     def calc_area(self):
#         area=3.14*(self.radius**2)
#         print("area:",area)
#     def calc_peri(self):
#         perimeter=2*3.14*self.radius
#         print("perimeter:",perimeter)
# c1=Circle()
# c1.calc_area()
# c1.calc_peri()

#create class named Book with attributes title,author,pages,price,language and methods
#gettitle(),getauthor(),getprice(),settitle(),setauthor(),setprice()
# class Book():
#     def __init__(self):
#         self.title=input("enter the title")
#         self.author=input("enter the author")
#         self.pages=int(input("enter the pages"))
#         self.price=int(input("enter the price"))
#         self.language=input("enter the language")
#     def gettitle(self):
#         print("title:",self.title)
#     def getauthor(self):
#         print("author:",self.author)
#     def getprice(self):
#         print("price:",self.price)
#     def settitle(self):
#         self.title=input("enter the new title")
#         self.gettitle()
#         #print("title:",title)
#     def setauthor(self):
#         self.author=input("enter the  new author")
#         self.getauthor()
#         #print("author:",author)
#     def setprice(self):
#         self.price=int(input("enter the new price"))
#         self.getprice()
#         #print("price:",price)
# b1=Book()
# b2=Book()
# b1.gettitle()
# b2.gettitle()
# b1.getauthor()
# b1.getprice()
# b1.settitle()
# b1.setauthor()
# b1.setprice()

#create a class named account with attributes accno,accname,balance and methods
#withdraw(),deposit(),showbalance()
class Account():
    def __init__(self):
        self.accno=int(input("enter the account number"))
        self.accname=input("enter the account name")
        self.balance=int(input("enter the balance"))
    def withdraw(self):
        amount=int(input("enter the amount to withdraw"))
        self.balance=self.balance-amount
        self.showbalance()
    def deposit(self):
        add=int(input("enter the amount to add"))
        self.balance=self.balance+add
        self.showbalance()
    def showbalance(self):
        print(self.balance)
a1=Account()
a2=Account()
l=[a1,a2] #objecta added to a list
number=int(input("enter the number"))
for i in l:
    if(i.accno==number):
        i.showbalance()
else:
    print("invalid account no")
    #print(i.accno,i.accname,i.balance)  #for taking accessing we should call objectname

# a1.withdraw()
# a1.deposit()
# a1.showbalance()