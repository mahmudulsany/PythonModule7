#A program that asks the user to enter names until he/she enters an empty string.
#Use the set data structure to store the names.
names=set()
while True:
    name=input("Enter a name: ")

#After each name is read the program either prints out New name or Existing name depending on whether the name was entered for the first time.
    if name=="":
        break
    if name in names:
        print("Existing name.")
    else:
        print("New name.")
        names.add(name)
#Finally, the program lists out the input names one by one, one below another in any order.
for name in names:
    print(name)