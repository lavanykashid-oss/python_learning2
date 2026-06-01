
#reading file

file = open("demo.txt", "r")
content = file.readline()
print(content)
file.close()


#writing in file 

# "w" mode deletes old content first.
# If file does not exist, Python creates it.

file = open("new.txt", "w")
file.write("Added the new line in txt file.")
file.close()


# using loop 

file = open("demo.txt", "r")

for line in file:
    print(line)

file.close()




# apppend "a" add data to end without deleting old content.
file = open("new.txt", "a")
file.write("\nThis is appended text")
file.close()




# creaing new file uses "x"

file = open("newfile.txt","x")
file.write("New File Created")
file.close()

# Function	    Purpose
# read()	 -  Reads entire file
# readline() -	Reads one line
# readlines()-	Reads all lines into list
# write()	 -  Writes data
# close()	 -  Closes file



#Copy Content from One File to Another

with open("demo.txt", "r") as source:
    data = source.read()

with open("destiantion.txt","w") as dest:
    dest.write(data)

print("file copied succesfully")




# deleting file

# import os
# os.remove("newfile.txt")