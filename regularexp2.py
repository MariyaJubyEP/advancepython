#match
import re
# s="hi world hello python"
# m=re.match(r'hi',s)
# if(m):
#     print(m)
#     print(m.group())     #printing the match value
#     print("match found")
# else:
#     print("no match found")
#
# #program for no match
# s="hello world hello python"
# m=re.match(r'hi',s)
# if(m):
#     print(m)
#     print(m.group())     #printing the match value
#     print("match found")
# else:
#     print("no match found")
#
# #program for match
# s="hello world hello python"
# m=re.match(r'hello',s)
# if(m):
#     print(m)
#     print(m.group())     #printing the match value
#     print("match found")
# else:
#     print("no match found")


#search
# s="hello world hello python"
# m=re.search(r'hello',s)
# if(m):
#     print(m)
#     print(m.group())     #printing the match value
#     print("match found")
# else:
#     print("no match found")


#sub
# s="john@abc.com and mike@pqr.com"
# m=re.sub(r'@[a-z]+','@gmail.com',s)
# print(m)

#split
s="1.python 2.java 3.php"
m=re.split(r'\d',s)
print(m)
s="1.python 2.java 3.php"
m=re.split(r'\s',s)
print(m)