#Set - Collection of multiple items stored in a single variable using curly brackets.

"""Set - Unordered,Immutable,Iterable & Not Allow duplicates."""

"""In python set itself is mutable(add and remove items),but individual items(strings,integers,tuples) are immutable."""

usb_devices={"Pendrive","Keyboard","Mouse","Mouse","Pendrive"}

print(usb_devices)

print(type(usb_devices))

usb_devices.add("Barcode Scanner") #Add one element 

usb_devices.update(["Bluetooth chip","Network adaptor"]) #Add multiple elements

usb_devices.remove("Pendrive") #Remove element

usb_devices.discard("CAN") # No error

print(usb_devices)

# print(usb_devices[0]) - Seta are not indexed.

print(len(usb_devices))

for item in usb_devices:
    print(item)

print("Pendrive" in usb_devices) # Membership Operator

interfaces=usb_devices.copy() #Copy and creates a new set

interfaces.pop() #Removes Random elements

print(interfaces)

interfaces.clear() #Removes Everything

print(interfaces)


