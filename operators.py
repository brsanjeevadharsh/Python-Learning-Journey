#Operators-symbol or keyword that performs operations on operands(values or variables)

#Arithmetic Operators - Perform Mathematical Calculations on Numbers/Data
passed_tests=29
failed_tests=4
total_tests=passed_tests+failed_tests
remaining_tests=34-total_tests
total_runs=2*total_tests #Validation Cycle
batch_count=total_tests//10
remaining_batch_count=total_tests%10

print("Arithmetic Operators")
print(passed_tests)
print(failed_tests)
print(total_tests)
print(remaining_tests)
print(total_runs)
print(batch_count)
print(remaining_batch_count)

#Relational Operators - Compare Two Values
memory_size=4096
required_memory=2048
interface_name="eth0"

print("Relational Operators")
print(memory_size!=required_memory)
print(memory_size==required_memory)
print(memory_size>required_memory)
print(memory_size<required_memory)
print(memory_size>=required_memory)
print(memory_size<=required_memory)

print(interface_name=="eth0")

#Logical Operator - Used to combine or Modify Conditions and return either True/False

# 1-WiFi Test
wifi_detected=True
internet_ping=True
status=("PASS" if wifi_detected and internet_ping else "FAIL")
print(f"Wifi:{status}")

# 2-Network Availability
wifi_connected=True
ethernet_connected=False
status=("PASS" if wifi_connected or ethernet_connected else "FAIL")
print(f"Network Availability:{status}")

# 3-USB Detection
usb_detected=False
status=("PASS" if usb_detected else "FAIL")
print(f"USB_Test:{status}")


#Conditional Operator
emmc_size=29.14
status="PASS" if emmc_size>=29.14 else "FAIL"
print("Conditional Operator:",status)


#Assignment Operator - Assign or Update a value in a variable

"""=
+=
-=
*=
/=
%=
**=
//="""

