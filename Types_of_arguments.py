#Arguments - Actual values passed to a function when it is called.

#Types of arguments

#Positional arguments
def name(a,c,d):
    print(a,c,d)
name(2,3,4)

#Default Arguments
def name(a=0,c=1,d=6):
    print(a,c,d)
name(2,3,4)
name(2,3)
name(2)
name()

#Keyword Arguments
def name(a,c,d):
    print(a,c,d)
name(2,3,4)
name(c=5,a=10,d=100)

#Arbitrary positional arguments
def name(*a):
    print(a)
name(1,2,3,4,5)

#Arbitrary keyword arguments
def name(**a):
    print(a)
name(name="sanjeev",age=24,role="eng student")



