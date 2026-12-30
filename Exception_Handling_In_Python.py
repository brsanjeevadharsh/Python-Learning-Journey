#Error - An Error is a problem in a program that prevents it from executing correctly.
#Exception - Event that occurs during program execution and interrupts the normal flow of the program
#Exception - Base Class for most ordinary application errors
#BaseException - Root Class for Python's Built in exception hierarchy
"""BaseException
│
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
├── BaseExceptionGroup
│
└── Exception
    │
    ├── NameError
    ├── ValueError
    ├── TypeError
    ├── AssertionError
    ├── ZeroDivisionError
    ├── IndexError
    ├── KeyError
    ├── OSError
    │   ├── FileNotFoundError
    │   └── PermissionError
    │
    └── RuntimeError"""

try:
    a=10
    print(c)
except NameError:
    print("Name Error :Unknown Variable element Declared\n")

try:
    a=10
    c="desk"
    print(a+c)
except TypeError:
    pass

try:
    a=10
    c=0
    print(a/c)
except NameError:
    print("Name Error\n")
except Exception:
    print("No output,Error Occurs\n")


#Multiple Except Blocks
try:
    memory_size=int("Invalid")
    percentage=100/memory_size

except ValueError:
    print("Invalid Memory Value")

except ZeroDivisionError:
    print("Memory value cannot be zero")

except Exception as error:
    print(f"Unexpected error:{error}")


#Advanced Concept
try:   #Execute Operation
    memory_size=int("4096")
    print("Memory Conversion successfull")
except ValueError:    #Handle Exception if exception occurred
    print("Invalid Memory Value")
else:       #Execute if no exception occurred
    print("Memory Test completed")
finally:    #Always execute during normal exception handling
    print("Validation process finished")
    

#Import Error and Module not found error
try:
    import qcs615
except ModuleNotFoundError:
    print("Required Module is not installed")

#File Not Found Error
try:
    with open("hello123.txt","r")as file:
        print(file.read())
except FileNotFoundError:
    print("Required file is not found or created")

#OS Error & Permission Error
try:
    with open("gpio.txt","w") as file:
        file.write("646")
        print("Data written")
except PermissionError:
    print("Permission denied")

#Key Error in Dictionary
try:
    test_result={"Test":"Memory","Status":"Pass"}
    print(test_result["Test1"])
except KeyError:
    print("Required Key is not Found")

#Index Error - Occurs when acccessing a invalid index in a sequence
try:
    test_cases=["Memory","eMMC","Ethernet"]
    print(test_cases[4])
except IndexError:
    print("Required Test case does not exists")

#Assert - Used to check whether a condition is True
    #Condition_1 - True - Execution occurs
    #Condition_2 - False -Raises an Assertion Error

#Program-1 : Condition_1
try:
    memory_size=4096
    assert memory_size>=2048,"Memory Requirement failed"
    print("Memory test passed")
except AssertionError as error:
    print(f"Assertion Error:{error}")

#Program-2 : Condition_2 - Using try and catch block
try:
    memory_size=1024
    assert memory_size>=2048,"Memory Requirement failed"
    print("Memory test passed")
except AssertionError as error:
    print(f"Assertion Error:{error}")

#Raise - Explicitly trigger an exception
memory_size=1024
try:
    if memory_size<2048:
        raise ValueError("Memory Requirement Failed")
    print("Memory Test Pass above 2048")
except ValueError as error:
    print(f"Memory Size Test Fail:{error}")

#Raising Exception using if&elif
try:
    a=100
    c=100
    if a==c:
        raise Exception
    elif a<c:
        raise Exception
    print(a+c)
except Exception:
    print("Error:You can't process the same values")

#Custom Exception - Exception defined by programmer using a class
class EqualError(Exception):
    "Raised when memory equals to Reference Value"
    pass
class ValueSmallerError(Exception):
    "Raised when memory is below the Reference Value"
    pass

try:
    a=10
    c=20
    if a==c:
        raise EqualError("Error:Equals-NA")
    elif a<c:
        raise ValueSmallerError("Error:Smaller-NA")
    else:
        print(a+c)
except EqualError as error:
    print(error)
except ValueSmallerError as error:
    print(error)

    
