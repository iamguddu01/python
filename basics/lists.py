list = ["Govind", "Ram", "Ramu", "Kumar"]
print(list[1])
print(list[0:3]) # Slicing
print(len(list))

# Hopping
print(list[0:4:2])

# Changing
list[2] = "Rana"
print(list)

list[0:2] = ["Mukesh", "Suresh"] # Replacing through slicing (pass the list which you want to replace else it will consider it as single single elements)
print(list)

list[1:1] = ["Jon", "jon", "jon"] # The destination was not defined so all the value after 1 will be shift 
print(list)

list[1:4] = [] # The value from idx 1 to 3 will be removed 
print(list)

# Loop in list
for name in list :
    print(name, end= " > ") # end keyword will add something which you will define after each name
    
if "Rana" in list:
    print("Present in list")

list.append("vivek") # Add data in last
print(list)

popped = list.pop() # Remove last data
print(popped)

remove = list.remove("Rana") # Remove is used to remove a specific data, but no data will be stored in remove variable like pop
print(remove)
print(list)

list.insert(1, "RANA") # To insert data in specific idx
print(list)

copy_list = list.copy() # This copy has separate reference in memory both of them are not pointing to same 

squared_num = [x**2 for x in range(10)] # Getting squared numbers from range 0 to 10 (comprehension list)
print(squared_num)

