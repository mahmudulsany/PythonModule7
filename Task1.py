#A program that asks the user for a number of a month.
num_of_season=int(input("Enter the number of season:"))

#then prints out the corresponding season (spring, summer, autumn, winter).
seasons=("Winter","Spring","Summer","Autumn")

#Save the seasons as strings into a tuple in your program.
index=(num_of_season%12)//3

#We can define each season to last three months, December being the first month of winter.
print(f"The season is {seasons[index]}.")