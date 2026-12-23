#String Functions

#Capitalize - first ch- upper
txt="hello and welcome to my world"
print(txt.capitalize())

#O/P : Hello and welcome to my world

#Casefold - all ch - lower
txt="Hello AND WeLCome to my worLD"
print(txt.casefold())

#O/P : hello and welcome to my world

#centre
txt="banana"
x=txt.center(20)
print(x,"is my favourite food",sep=" ")

txt="aaabbc"
#Count of a
a=txt.count("a")
print(a)

#Count of b
b=txt.count("b")
print(b)

#Count of c
c=txt.count("c")
print(c)

#endswith
txt="Hello Welcome to my world."

#True Condition
endswith=txt.endswith("world.")
print(endswith)

#False Condition
endswith=txt.endswith("my")
print(endswith)

#Expand Tabs - String method used to replace all tab characters in a string with spaces
txt="H\te\tl\tl\t\to"
x=txt.expandtabs(2)
print(x)

#Find - Returns the first occurrence of a substring.
txt="Hello welcome to my world"
x=txt.find("e",0,12)
y=txt.find("e",9)
z=txt.find("e",0)
print(x,y,z)

#rfind - Returns the highest index position where it last appears
txt="Hello welcome to my world"
x=txt.rfind("e",0)
print(x)


#format - Insert variables values expressions into a template string.
num1=78.693
num2=75.639
txt="For only {cost:.2f} dollars!"
print(txt.format(cost=num1+num2))

#Index - returns the lowest index and if not found shows value error

txt="Hello welcome to my world"
x=txt.index("e")
y=txt.index("e",3)
print(x,y)
#z=txt.index("e",3,7) Value Error - Element not found in the given index range.

#Isalnum - Isalphanumeric

txt="Company12"
x=txt.isalnum()
print(x) #True

txt="Company*12"
y=txt.isalnum()
print(y) #False

#isalpha - Username
txt="CompanyX"
x=txt.isalpha()
print(x)

txt="CompanyX*131"
x=txt.isalpha()
print(x)

#isascii - All the keyboard letters accepted
txt="company~123"
x=txt.isascii()
print(x)

#isdigit (0-9) - Returns true when digit is there
txt="50800"
x=txt.isdigit()
print(x)

#isidentifier - Checks whether a python string is valid identifier
txt="Demo_123"
x=txt.isidentifier()
print(x)

#islower - Returns True if there is atleast one lowercase letter and no uppercase letters
txt="hello world!"
x=txt.islower()
print(x)

#isupper - Returns True if there is atleast one uppercase letter and no lowercase letters
txt="HELLO WORLD!"
x=txt.isupper()
print(x)

#isnumeric (0-9),(I-IX),(1/2)
txt="565543"
x=txt.isnumeric()
print(x)

print("isprintable")
#isprintable - Built in string method to check all strings are printable
a="sanjeevadharsh"
b="sanjeev\tadharsh\n"
print(a.isprintable())
print(b.isprintable())

print("ispace")
#isspace
txt=" "
x=txt.isspace()
print(x)

txt=""
x=txt.isspace()
print(x)

#join - Combine multiple string into single string
a=["s","a","n","j","e","e","v"]
print(a)
res="".join(a)
print(res)

#split - Break a string into multiple parts and return a list
a="kavin,arun,sanjeev,pradeep"
print(a.split(","))

#just
#ljust-left aligns a string
#rjust-right aligns a string
a="sanjeev"
print(a.ljust(10,"*"),"is a good man")
print(a.rjust(10),"is a good man")

#Strip - Remove Unwanted spaces or specific characters
a="###brsanjeevadharsh###"
print(a.strip("#"),"is a good man")
print(a.lstrip("#"),"is a good man")
print(a.rstrip("#"),"is a good man")

#Partition - Divide a string into three parts returns tuple
txt="I could eat bananas all day"
x=txt.partition("bananas")
print(x)

#Swapcase
txt="Hello my Name"
print(txt.swapcase())

#Title
txt="Welcome to my Python Learning Journey"
x=txt.title()




