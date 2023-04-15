address_tuple = (input("Please enter your last name: "), input("Please enter your first name: "), #asks the user
input("Please enter your street number: "), input("Please enter your street name: "), #to enter the different
input("Please enter your apartment/PO BOX number (if not applicable, please enter 'N/A'): "), #parts of their
input("Please enter your city name: "), input("Please enter your state name: "), #address information for it to
input("Please enter your ZIP code number: ")) #be printed out in its proper format

last_name = (f"{address_tuple[0].title()}") #sorts the 8 different indexed tuple objects into seperate variables
first_name = (f"{address_tuple[1].title()}") #allows for easier readability and simplification of the code
street_number = (f"{address_tuple[2].title()}") #the use of .title() and .uppper() are meant to try to enforce
street_name = (f"{address_tuple[3].title()}") #proper formating of data entries by the user by changing the
po_box = (f"{address_tuple[4].upper()}") #string objects of the tuple to title case and upper case respecively
city = (f"{address_tuple[5].title()}") #just in case of user entered errors
state = (f"{address_tuple[6].title()}")
zip_code = (f"{address_tuple[7]}")

while len(zip_code) != 5: #checks if the length of the zip code entered by the user is five digits
    zip_code = input("Please re-enter your ZIP code number: ") #meant to try to ensure proper formating of data 
                                                                #entries by the user

print(f"{last_name}, {first_name}") #prints out first line of the address
print(f"{street_number} {street_name}") #prints out second line of the address
if po_box != "N/A": #checks if entered is an applicable PO BOX before printing out the third line of the address
    print(f"PO BOX {po_box}")
print(f"{city}, {state} {zip_code}") #prints out fourth line of the address