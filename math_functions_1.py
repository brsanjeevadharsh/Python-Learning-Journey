#Math library functions

import math

#Ceil
y=35.1
print(math.ceil(y))

y=-35.1
print(math.ceil(y))

#Floor
y=35.9
print(math.floor(y))

y=-35.9
print(math.floor(y))

#Trunc - Return truncated part of the Integer
y=35.9
print(math.trunc(y))


#abs- Used to Convert negative no to positive number and to find value of complex number

y=-9
print(abs(y))

y=3-4j
print(abs(y))


#pow - Calculates the exponents - Output is Float value
z=math.pow(2,3)
print(z)

#fabs - removes negative sign & always displays output as float

print(math.fabs(-66.589))
print(math.fabs(-5))

#Factorial of number - Returns positive integer value
print(math.factorial(4))

#fsum - Sum of sequence of floating point numbers with high precision - O/P:Float value

print(math.fsum([100,200,300]))


#gcd - Greatest Common divisor
print(math.gcd(12,18))
print(math.gcd(12,18,24))
print(math.gcd(0,5))
print(math.gcd(0,0))
print(math.gcd())

#isclose - Compare the closeness of two values
print(math.isclose(1.233,1.233))
print(math.isclose(1.233,1.2330000001))
a=0.1+0.2
b=0.3
print(a==b)
print(math.isclose(a,b))
c=100
d=105
print(math.isclose(c,d,rel_tol=0.1))


#prod(Multiplication of list or tuple)
a=(2,20,2)
print(math.prod(a))

#Remainder(O/P:Floating Type)
print(math.remainder(10,9))
