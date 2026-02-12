class Account():
    def __init__(self):
        self.accno=int(input("enter the account no"))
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
l=[]
while(1):
    print("Banking operations")
    print("1.create account")
    print("2.withdraw")
    print("3.deposit")
    print("4.show balance")
    print("5.exit")
    ch=int(input("enter the choice"))
    if(ch==1):
        a=Account()
        l.append(a)
        print(l)
    elif(ch==2):
        number=int(input("enter the number"))
        for i in l:
            if(i.accno==number):
                i.withdraw()
                break
        else:
            print("invalid account no")
    elif(ch==3):
        number=int(input("enter the number"))
        for i in l:
            if(i.accno==number):
                i.deposit()
                break
        else:
            print("invalid account no")
    elif(ch==4):
        number = int(input("enter the number"))
        for i in l:
            if (i.accno==number):
                i.showbalance()
                break
        else:
            print("invalid account no")
    else:
        exit()