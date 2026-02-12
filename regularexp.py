import re
# s=""" John is 18 and Sam is 32
#       Mike is 40 and Joseph is 80"""
# m=re.findall(r'[A-Z][a-z]+',s)
# print(m)
# a=re.findall(r'[0-9]{2}',s)
# print(a)

#s="abd abcd abccd abcccd abed"
# a=re.findall(r'abc*d',s)  #['abd', 'abcd', 'abccd', 'abcccd']
# print(a)

# a=re.findall(r'abc+d',s)   #['abcd', 'abccd', 'abcccd']
# print(a)

# a=re.findall(r'abc?d',s)    #['abd', 'abcd']
# print(a)

# a=re.findall(r'abc{2}d',s)     #['abccd']
# print(a)

#find all words starting with s,p,r and end with at
# s="sat mat pat rat cat"
# a=re.findall(r'[spr]at',s)    #['sat', 'pat', 'rat']
# print(a)

#find all words starting with  excepts,p,r and end with at
# s="sat mat pat rat cat"
# a=re.findall(r'[^spr]at',s)     #['mat', 'cat']
# print(a)

#given a string
# s="python is a programming language"
# #find all 1,2,3 letter words from the string
# a=re.findall(r'\b[a-z]{1,4}\b',s)
# print(a)
#
#
# #given a string
# s="1234 67889 3566736 5679 86342134"
# #find all 3,4,5 digits from the string
# d=re.findall(r'\b[0-9]{3,5}\b',s)
# print(d)

# s="#hello, hello $hello# .hello _helloworld _hello?"
# a=re.findall(r'hello',s)
# print(a)      #['hello', 'hello', 'hello', 'hello', 'hello', 'hello']
# a=re.findall(r'\bhello\b',s)
# print(a)

