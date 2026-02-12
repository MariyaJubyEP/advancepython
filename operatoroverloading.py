class A():
    def __init__(self):
        self.n=int(input("enter the number"))
    def __add__(self, other):  #dunder methods or magic methods used to customize built in operations
        return self.n+other.n
    def __sub__(self, other):
        return self.n-other.n
    def __mul__(self, other):
        return self.n*other.n

a=A()
b=A()
print(a+b)
print(a-b)
print(a*b)