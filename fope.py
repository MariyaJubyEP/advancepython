#to open a file to read the contents
#f=open('k.txt','r')
#print(f.read())
# s=f.read()
# print(s)
#print(type(s))   #string

#read with size
#print(f.read(10))

#to read a single line
# print(f.readline())
# print(f.readline())


#to read the lines
# s=f.readlines()
# print(s)
# print(type(s))    #list

#write a program to find the number of lines in a text file
# f=open('k.txt','r')
# s=f.readlines()
# print(len(s))

#write a program to find the words in a text file
# f=open('k.txt','r')
# s=f.read()
# w=s.split()
# print(len(w))


#write a program to print the last 5 lines from a file
# f=open('k.txt','r')
# s=f.readlines()
# for i in range(-5,0):
#     print(s[i])


#write a program to change the second line in a txt file
# f=open('k.txt','r')
# l=f.readlines()
# l[1]='java \n'
# print(l)
# f=open('k.txt','w')
# f.writelines(l)


#write a program to find the number of letters ,numbers of spaces and number of digits in a file
# f=open('k.txt','r')
# s=f.read()
# letters=s.isalpha()
# spaces=s.isspace()
# digits=s.isdigit()
# print(letters)
# print(spaces)
# print(digits)

# f=open('k.txt','r')
# s=f.read()
# letters=0
# spaces=0
# digits=0
# for i in s:
#     if i.isalpha():
#         letters=letters+1
#     elif (i==" "):
#         spaces=spaces+1
#     elif i.isdigit():
#         digits=digits+1
# print(letters)
# print(spaces)
# print(digits)