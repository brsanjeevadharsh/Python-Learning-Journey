#Random Module - Built in Python Module used to generate random numbers,select random numbers,shuffle collections and simulate random events.
import random
print(random.random())
print(random.randint(1,6)) #Syntax:random.randint(a,b) where a & b are integers
print(random.randrange(2,11,2)) #Syntax:random.randint(start,stop,step)
print(random.uniform(1.5,5.5)) #Syntax:random.uniform(a,b) where a & b are floating point numbers

#random.choice - Selects 1 random element from non empty sequence.
languages=("Hindi","English","Tamil") 
print(random.choice(languages))

#random.choices - Selects multiple random element from non empty sequence(With Replacement)
numbers=[10,20,30,40,50,60,70]
print(random.choices(numbers,k=3))

fruits=["Apples","Bananas","Orange"]
result=random.choices(fruits,weights=[60,30,10],k=1)
print(result) #Here weights denote the probability

#random.sample() - Selects multiple elements from non empty sequence(Without replacement)
numbers=[10,20,30,40]
print(random.sample(numbers,3))

#Shuffle - Randomly rearrange the elements in the list
numbers=[1,2,3,4,5]
random.shuffle(numbers)
print(numbers)

#getrandbits (0 to 2 power n)
n=4
print(random.getrandbits(n))

#gauss - Generates random floating point number using guassian(Normal)distribution
#Syntax - random.gauss(mu,sigma)
value=random.gauss(100,10)
print(value)

#seed - initialises or resets the random no generator with the seed value
random.seed(10)
print(random.random()) #o/p - 0.5714025946899135

random.seed(10)
print(random.random()) #o/p - 0.5714025946899135




