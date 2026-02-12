class Vechicle():
     def __init__(self):
         print("Enter the Vechicle details")
         self.brand=input("enter the brand name")
         self.model=input("enter the model")
         self.color=input("enter the color")
         self.year=int(input("enter the year"))
     def show(self):
         print("vechicle details")
         print("brand name:",self.brand)
         print("color name:",self.color)
         print("model :",self.model)
         print("year:",self.year)
class Car(Vechicle):
     def __init__(self):
         super().__init__()
         self.fueltype=input("enter the fuel type")
     def show(self):
         super().show()
         print("fueltype:",self.fueltype)
class Bike(Vechicle):
    def __init__(self):
        super().__init__()
        self.cc=input("enter the cc")
    def show(self):
        super().show()
        print("cc:",self.cc)
l=[]
while(1):
    print("Vechicle details")
    print("1.add the car detail")
    print("2.show the bike details")
    print("3.show all details")
    print("4.exit")
    ch = int(input("enter the choice:"))
    if (ch == 1):
        c=Car()
        l.append(c)
        print("car details added succesfully")
    elif(ch==2):
        b=Bike()
        l.append(b)
    elif(ch==3):
        for i in l:
            i.show()
    else:
        exit()