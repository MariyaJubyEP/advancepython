class Book():
    def __init__(self):
        self.bookno=int(input("enter the book no"))
        self.title=input("enter the title")
        self.author=input("enter the author")
        self.pages=int(input("enter the pages"))
        self.price=int(input("enter the price"))
        self.language=input("enter the language")
    # def addbooks(self):
    #     book=input("enter the book")

    # def showallbooks(self):
    #     print("author:",self.author)

    def showdetails(self):
        print("Book details")
        print("Book number:",self.bookno)
        print("title:",self.title)
        print("author:",)

    def updatebook(self):

    def deletebook(self):



l=[]
while(1):
    print("Library operations")
    print("1.Add books")
    print("2.show all books")
    print("3.show details of a particular book")
    print("4.update a book")
    print("5.delete a book")
    print("6.exit")
    ch=int(input("enter the choice"))
    if(ch==1):

    elif(ch==2):

    elif(ch==3):

    elif(ch==4):

    elif(ch==5):

    else:
        exit()