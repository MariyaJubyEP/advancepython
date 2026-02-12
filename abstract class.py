from abc import ABC,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
class Rectangle(Shape):
    def __init__(self):
        self.length=int(input("enter the length"))
        self.breadth=int(input("enter the breadth"))
    def area(self):
        print("Area :",self.length*self.breadth)
    def perimeter(self):
        print("Perimeter :",2*(self.length+self.breadth))
class Circle(Shape):
    def __init__(self):
        self.radius=int(input("enter the radius"))
    def area(self):
        print("area :",3.14*self.radius**2)
    def perimeter(self):
        print("perimeter :",2*3.14*self.radius)
r=Rectangle()
r.area()
r.perimeter()
c=Circle()
c.area()
c.perimeter()