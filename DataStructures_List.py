#Data_Structures-Way of storing and Organising data so it can be accessed and manipulated efficiently.

"""Python Inbuilt Datastructures :List,Tuple,Set,Dictionary"""

#List - Collection of multiple items stored in a single variable using square Brackets.

"""List - Ordered,Mutable,Iterable & Allow duplicates."""

test_cases=["Software Version","Memory","eMMC","USB","Ethernet"] #Initialize the list

print(f"Original List : {test_cases}") # Print Original List

print(f"Accessing Index Elements 0,1,-1:{test_cases[0]},{test_cases[1]},{test_cases[-1]}") #Accessing Elements

print(f"Length:{len(test_cases)}") # Print length

test_cases.append("WiFi")#Append Elements -c

test_cases.insert(4,"PCIe") #Insert Elements -c

print(test_cases)

print(test_cases.index("Memory")) #Returns Position

print(test_cases.count("Memory")) #Return Count Occurences

print("Memory1" in test_cases) #Membership Operator-Returns True or false

new_list=test_cases.copy() #Create Separate Copy 

test_cases.extend(["Bluetooth","CAN"]) #Extend - To add multiple test cases. -c

print(test_cases)

test_cases.remove("USB") #Removes by value

test_cases.pop(2) #Removes by index

#test_cases.clear() #Removes Everything

test_cases.sort() #Supports Alphabetical and Numerical Sorting -c

test_cases.reverse()#Reverse the items in list -c

#Nested List

validation_db=[
    ["Software","cat /etc/os-release"],
    ["Memory","cat /proc/meminfo"],
    ["Ethernet","ifconfig eth0"]
    ]

print(validation_db)
print(validation_db[0])
print(validation_db[0][1])
print(validation_db[0:3:2])

#Important Build in Functions:

num=[10,20,30,40,500]

print(max(num))

print(min(num))

print(sum(num))

print(all(num)) #All test case passed

print(any(num)) #Atleast one passed

num.append(0)

print(all(num)) #All test case passed

print(any(num)) #Atleast one passed

#To print list

for i in num:
    print(i)


#Sample Project Code - Reference
"""commands = [
    "cat /etc/os-release",
    "cat /proc/meminfo",
    "fdisk -l",
    "ifconfig eth0",
    "lsusb"
]

for cmd in commands:
    run_adb(cmd)

results = []

results.append({
    "Test":"Memory",
    "Status":"PASS"
})"""












