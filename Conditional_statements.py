#Conditional statements

#if else
age=int(input("Enter the age: "))
if age>=21 and age<=55:
    print("Eligible to apply for loan")
else:
    print("Not eligible to apply for loan")



#elif
age1=int(input("Enter the age: "))
if age1<21:
    print("Better to come after 20")
elif age1>=21 and age1<=55:
    print("Eligible to apply for loan")
elif age1>=56 and age1<=59:
    print("Waiting list")
else:
    print("Not eligible to apply for loan")



#Nested if

pwd=int(input("Enter your desktop pin"))
if pwd==123:
    pwd=int(input("Enter your gmail pin"))
    if pwd==456:
        print("Ready to access")
    else:
        print("Invalid gmail account")
else:
    print("Invalid credential")



#Conditional looping control statements
#While
#for
#Nested for

a=1
while(a<=5):
    print(a)
    a+=1


while a<=5:
    print(a,end='')
    a+=1


#while True:
    #print("B R Sanjeevadharsh")

a="abcdefghijkl"
print(a[1:11])

for i in range(1,9,2):
    print(i,end=' ')
