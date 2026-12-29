#File Handling - Process of Creating,Opening,Reading,Writing,Appending and Closing Files using Python
#File access modes:
#r-Read
#w-Write
#a-Append
#x-Create
#r+-Read + Write
#w+-Write + Read
#a+-append+Read
#rb-Read Binary
#wb-Write Binary

#Relative Path - Program's Current Working Directory
#Absolute Path - Specifies Complete Location
#pathlib - Python's file path management module
#Path-A class used to represent filesystem paths

from pathlib import Path
REPORT_FILE=Path("D:\Read_write_test\QCS615_Report.txt")
#Create a File

if not REPORT_FILE.exists():
    file=open("D:\Read_write_test\QCS615_Report.txt","x")
    print("File Created successfully")
    file.close()

else:
    print("File Already Exists")

#Write to File
file=open("D:\Read_write_test\QCS615_Report.txt","w")
file.write("QCS615 Validation Report\n")
file.write("Software Version:PASS\n")
file.close()

#Read a File
file=open("D:\Read_write_test\QCS615_Report.txt","r")
content=file.read()
print(content)
file.close()

#Append to a file
file=open("D:\Read_write_test\QCS615_Report.txt","a")
file.write("Ethernet test:Pass\n")
file.write("WiFi test:Pass\n")
file.close()

#Different methods for reading files
file=open("D:\Read_write_test\QCS615_Report.txt","r")
print(file.read())
file.close()

file=open("D:\Read_write_test\QCS615_Report.txt","r")
print(file.readline())
file.close()

file=open("D:\Read_write_test\QCS615_Report.txt","r")
print(file.readlines())
file.close()

#Different methods of opening files
#Without with - Manually closing files
file=open("D:\Read_write_test\QCS615_Report.txt","r")
print(file.read())
file.close()

#Using with - Automatically closing files
with open("D:\Read_write_test\QCS615_Report.txt","r") as file1:
    print(file1.read())

