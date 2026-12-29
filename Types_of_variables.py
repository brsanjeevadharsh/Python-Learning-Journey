#Types of Variables
#Local Variables
#Global Variables
#Non local Variables
#Instance Variables
#Class Variables

#Local Variables - Declared inside a function

print("Local Variables")
def employee():
    name="sanjeevadharsh"
    age=22
    print(name)
    print(age)

employee()


#Global Variables - Defined outside functions at module level

print("Global Variables - 1")
gname="brsanjeevadharsh"
def family1():
    print(gname)    
family1()
print(gname)


print("Global Variables - 2")
def family2():
    global gname
    gname="sanjeevadharshbr"
    print(gname)
family2()
print(gname)


#Non Local Variables - Belongs to enclosing(outer) Function

#Example-1
def outer():
    count=0
    def inner():
        nonlocal count
        count+=1
        print("Inside inner:",count)
    inner()
    inner()
    print("Inside outer:",count)


outer()

#Example-2
def make_bank_account(initial_balance):
    balance=initial_balance
    def withdraw(amount):
        nonlocal balance
        if amount>balance:
            return "Insufficient Fund"
        balance-=amount
        return f"Remaining Balance: {balance}"
    print("Balance:",balance)
    return withdraw

my_account=make_bank_account(1000)
print(my_account(300))
print(my_account(700))
make_bank_account(2000)


#Instance Variables - hold data unique to each object(Eg:Each Employee name)
#Class Variables - hold data shared accross every object(Eg:Company Name)

class Student:
    school_name="LAEHSS" #Class Variables(Shared by all)
    def __init__(self,name,marks):
        self.name=name #Instance Variables(Unique per student)
        self.marks=marks #Instance Variables(Unique per student)
s1=Student("Sanjeev",95)
s2=Student("Gokul",100)
print(s1.school_name)
print(s2.school_name)
print(s1.name,s1.marks)
print(s2.name,s2.marks)

#Shadowing a Class Variable
print(s1.school_name)
print(s2.school_name)
Student.school_name="Velammal_School"
s1.school_name="Indian_Public_School" #Shadowing - Creates second school name
print(s1.school_name)
print(s2.school_name)

#Mutable Class Variables - List/Dictionary
class BuggyTeam:
    members=[]
t1=BuggyTeam()
t2=BuggyTeam()
t1.members.append("Rahul")
print(t2.members)


