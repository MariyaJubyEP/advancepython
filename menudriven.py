import os
def file_write():
    filename=input("enter the filename")
    f=open(filename,'w')
    contents=input("enter the contents")
    f.write(contents)
def file_read():
    try:
        filename=input("enter the filename")
        f=open(filename,'r')
        print(f.read())
    except:
        print("file not found")
    else:
        pass
def file_append():
    filename=input("enter the filename")
    f=open(filename,'a')
    contents=input("enter the contents")
    f.write(contents)
def file_search():
    filename=input("enter the filename")
    f=open(filename,'r')
    s=f.read()
    word=input("enter the word")
    if word in s:
        print("word is found")
    else:
        print("not found")
def file_deletion():
    filename=input("enter the filename")
    os.remove(filename)
    print("file deleted")
while(1):
    print("FILE OPERATIONS")
    print("1.file write")
    print("2.file read")
    print("3.file append")
    print("4.file search")
    print("5.file deletion")
    print("6.Exit")
    ch = int(input("Enter the Choice"))
    if ch in [1,2,3,4,5]:
        if(ch==1):
            file_write()
        elif(ch==2):
            file_read()
        elif(ch==3):
            file_append()
        elif(ch==4):
            file_search()
        elif(ch==5):
            file_deletion()
        else:
            exit()
