#Function - Reusable Block of code that performs a specific task when called

#No Argument No Return Type
def name():
    a=3
    b=4
    print(a+b)

name()

#No Argument with Return Type
def name():
    a=9
    b=9
    return a+b

print(name())
print(name()/2)
frnd=name()
print(frnd*frnd)

#With Argument with Return Type
def name(c,d):
    return c+d

print(name(1,3))
print(name(1,3)/2)
frnd=name(1,3)
print(frnd*frnd)

#With Argument no Return Type
def name(c,d):
    print(c+d)

name(1,3)
    
