class Book():
    def __init__(self):
        print("Enter book details:")
        self.bookno=int(input("Enter book number:"))
        self.title=input("Enter book title:")
        self.author=input("Enter author name:")
        self.pages=int(input("Enter number of pages:"))
        self.price=int(input("Enter book price:"))
        self.language=input("Enter book language:")
    def showdetails(self):
        print("Book details:")
        print("Book number:",self.bookno)
        print("Title:",self.title)
        print("Author:",self.author)
        print("Pages:",self.pages)
        print("Price:",self.price)
        print("Language:",self.language)
    def update(self):
        #attr=int(input("enter the book attribute:1.title,2.author,3.pages,4.price5.language"))
        print("Update book details:")
        self.title=input("Enter new title:")
        self.author=input("Enter new author:")
        self.pages=int(input("Enter new number of pages:"))
        self.price=int(input("Enter new price:"))
        self.language=input("Enter new language:")
        print("Book details updated successfully")
        self.showdetails
    # def delete(self):
    #     l.remove(self)
    #     print("book deleted")
library=[]
while(1):
    print("Library operations")
    print("1.Add Book")
    print("2.Show All Books")
    print("3.Show Details of a Particular Book")
    print("4.Update a Book")
    print("5.Delete a Book")
    print("6.Exit")
    ch=int(input("enter the choice:"))
    if(ch==1):
        b=Book()
        library.append(b)
        print("Book added successfully")
    elif(ch==2):
        # if len(library)==0:
        #     print("No books available")
        # else:
        #      print("All Books")
             for b in library:
                b.showdetails()
    elif (ch == 3):
        num = int(input("enter book number to search:"))
        for b in library:
            if (b.bookno == num):
                b.showdetails()
                break
            else:
                print("Book not found")
    elif (ch == 4):
        num = int(input("enter book number to update:"))
        for b in library:
            if (b.bookno == num):
                b.update()
                break
            else:
                print("Book not found")
    elif (ch == 5):
        num = int(input("enter book number to delete:"))
        for b in library:
            if (b.bookno == num):
                library.remove(b)
                print("Book deleted successfully")
                break
            else:
                print("Book not found")
    elif (ch == 6):
        print("Exit")
        break
    else:
        print("invalid")
