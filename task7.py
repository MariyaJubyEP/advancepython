# #Task7
import re
# # # #Q1.Find all words starting with s,p or r and ends at 'at
s="sat mat pat cat rat bat"
m=re.findall(r'[spr]at',s)
print(m)
# # #
# # # #Q2.Find all words starting with except s,p or r and ends at 'at'
# # # # s="sat mat pat cat rat bat"
m=re.findall(r'[^spr]at',s)
print(m)
# # # #
# # # #Q3.Find all 3,4 and 5 digit numbers from the string
s="123 6738 34556 355666 76767564 445222"
d=re.findall(r'\b[0-9]{3,5}\b',s)
print(d)

#
# # # #
# # # #Q4.Find all 3,4 and 5 letter words from the string

s="The quick brown fox jumps over the lazy dog"
m=re.findall(r'\b[a-z]{3,5}\b',s)
print(m)
# # #
# # #Q5.Write a program to find filenames with particular extension
s="p.txt j.html k.html i.html"
m=re.findall(r'[a-z].html',s)
print(m)
# # #Q6.Write a program to find words containing 'z' from a string
s="zabcd abcdz abzcd abcd"
m=re.findall(r'[a-z]*z[a-z]*',s)
print(m)

#Q7.Check whether the given string contains only lowercase, uppercase,digits and underscore

s="57767 dsfgdhfjv4567"
m=re.search(r'^[a-zA-Z0-9_]$',s)
if m:
    print(m)
else:
    print("not found")
#
# #Q8.Write a program to extract year/month/date from a url
s="www.washingtonpost.com/news/football-insider/wp/2016/09/02"
m=re.findall(r'\d{4}/\d{2}/\d{2}',s)
print(m)




# # #Q9.Replace \n with space
# #
s="""Keep the blue flag
flying high
Chelsea"""
m=re.sub(r'\n',' ',s)
print(m)
#
# # #output:Keep the blue flag

 # #output:Keep the blue flag flying high Chelsea
# #
# # #Q10.Replace dot,comma and space  with :
# # #
s="Python is a,Programming language."
m=re.sub(r'[., ]',':',s)
print(m)
# # # output:"Python:is:a:Programming:language:"
# #
# # #Q11.Remove all alphanumeric characters from the string
# # # #
import re
s="adfsgdhvj5678 &#%%^&& sfdhfhj _RfGGGG $%^&*^& ghjkkll"
m=re.sub(r'[a-z,0-9]',' ',s)
print(m)
# # #output:" &#%%^&&  _"


#
#
#Q12.Find all words starting with vowel and ends with vowel from the given string
s="red orange blue green apple"
m=re.findall(r'[aeiou][a-z]+[aeiou]',s)
print(m)

# # #Q13.Find the count of numbers in the string
s="One 1 two 2 three 3 four 4456787"
m=re.findall(r'[0-9]+',s)
print(len(m))