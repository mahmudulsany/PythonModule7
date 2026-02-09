#A program for fetching and storing airport data.
airport={}

#The program asks the user if they want to enter a new airport, fetch the information of an existing airport or quit.
while True:
    choice = input("Enter what you want?(New airport=N/ Fetch the information=F / quit=Q): ")

#If the user chooses to enter a new airport, the program asks the user to enter the ICAO code and name of the airport.
    if choice == "N":
        icao=input("Enter the ICAO code: ")
        a_name=input("Enter the name of the airport: ")
        airport[icao]=a_name

#If the user chooses to fetch airport information instead, the program asks for the ICAO code of the airport
    # and prints out the corresponding name.
    elif choice == "F":
        icao=input("Enter the ICAO code: ")
        print(f"The airport is: {airport[icao]}")

#If the user chooses to quit, the program execution ends.
    elif choice == "Q":
        break
#The user can choose a new option as many times they want until they choose to quit.
#(The ICAO code is an identifier that is unique to each airport.
#For example, the ICAO code of Helsinki-Vantaa Airport is EFHK.
#You can easily find the ICAO codes of different airports online.)