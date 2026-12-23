#Tuples - Collection of multiple items stored in a single variable using parenthesis.

"""Tuple - Ordered,Immutable,Iterable & Allow duplicates."""

#Tuple Packing means storing multiple values into one tuple.

board_info=("QCS615","LVDS","4GB RAM","32GB EMMC")

print(board_info)

print(type(board_info))

print(board_info[0])

print(board_info.count("QCS615")) # Count Occurences of items in tuple.

print(board_info.index("LVDS")) # Returns first matching position.

print(len(board_info)) # Returns length of Tuple

for item in board_info: #Iterate the Tuple Items
    print(item)

print("QCS615" in board_info) #Membership Operator

#How to modify a Tuple?

temp=list(board_info)

temp[1]="DSI"

board_info=tuple(temp)

print(board_info)

#Nested Tuple

validation_db = (
    ("Software", "cat /etc/os-release"),
    ("Memory", "cat /proc/meminfo"),
    ("Ethernet", "ifconfig eth0")
)

print(validation_db)

#Tuple Unpacking means Extracting values into variables

board,display,status=("QCS615","DSI","PASS")

print(board)

print(display)

print(status)

#Tuple Extended Unpacking at middle

board1,*pass1,remarks1=("LVDS1","PASS","PASS","PASS","GOOD")

print(board1)

print(pass1)

print(remarks1)

#Tuple Extended Unpacking at beginning

*pass2,board2,remarks2=("PASS","PASS","PASS","LVDS2","GOOD")

print(board2)

print(pass2)

print(remarks2)

#Tuple Extended Unpacking at End

board3,remarks3,*pass3=("LVDS3","GOOD","PASS","PASS","PASS")

print(board3)

print(pass3)

print(remarks3)

#Joining Tuples using +

basic_tests=("Memory","USB")

network_tests=("WiFi","Ethernet")

all_tests=basic_tests+network_tests

print(all_tests)

#Repeating Tuples

usb_tests=("USB",)

print(usb_tests*3)


#Important Build in Functions:

num=(0,20,30,40,500)

print(max(num))

print(min(num))

print(sum(num))

print(all(num))#All test case passed

print(any(num))#Atleast one passed

#-For projects we can use the tuple instead of list for storing commands because it is non-mutable.
































