#Dictionary:Stores data in the form of Key:Value

memory_test={"Test":"Memory","Status":"PASS"}

print(memory_test)
print(type(memory_test))

#Accessing Dictionary Values

#Using Key
print(memory_test["Test"])
print(memory_test["Status"])
#print(memory_test["Result"])Key Error

#Safer Way of accessing Value using Key
print(memory_test.get("Test"))
print(memory_test.get("Status"))
print(memory_test.get("Result")) #O/P:None

#Length of Dictionary
print(len(memory_test))

#Change Values
memory_test["Status"]="FAIL"
print(memory_test)

#Add New Item - Single Item
memory_test["Execution_Time"]=5
print(memory_test)

#Add Multiple Values - "update()"
memory_test.update({"Board":"QCS615","Interface":"USB"})
print(memory_test)

#Remove Items -pop()
memory_test.pop("Execution_Time")
print(memory_test)

#Remove last inserted item - popitem()
memory_test.popitem()
print(memory_test)

#del
del memory_test["Status"]
print(memory_test)

#Clear
#memory_test.clear()
print(memory_test)

#Loop Through Dictionary

for key in memory_test:
    print(key)

for value in memory_test.values():
    print(value)
    
#Loop through Dictionary - Key & Value

for key,value in memory_test.items():
    print(key,value)


#Dictionary Methods

    print(memory_test.keys())

    print(memory_test.values())

    print(memory_test.items())

#Creating Backup copy
    backup=memory_test.copy()
    print(backup)

#Nested Dictionary - Dictionary inside Dictionary
    validation_results={
        "Memory":{"Status":"Pass","Time":"5 sec"},
        "USB":{"Status":"Fail","Time":"2 sec"}
        }

    #Accessing the nested Dictionary
    print(validation_results["USB"]["Time"])
    print(validation_results)

#Dictionary inside List

    results=[
        {
            "Test":"Memory",
            "Status":"Pass"
        },
        {
            "Test":"USB",
            "Status":"Fail"
        },
        {
            "Test":"Ethernet",
            "Status":"Fail"
        }
        ]

    print(results)

#Multiple Test Results:
for result in results:
    print(
        result["Test"],
        result["Status"]
        )





