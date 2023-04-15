#This code is meant to be used by a relatively small sized motel to help both create a useable data frame work,
#as well as to create and sort tables.
import pandas as pd #Imports the needed third party code for data structuring and manipulation
import random #Imports the needed module for data generation
random.seed(2)

list_guests = [ #Initializes the list of nested dictionaries containing guest information 
    {'Name': (input("Please enter the guest's last name for Room 1: ").title()), #Asks user to input guest's name (put into title casse to minimize user error)
    'Balance ($)': round(random.uniform(0.00,1000.00), 2), #Randomly genereates a balance for the guest
    'Stay Length (days)': random.randint(1,7)}, #Randomly generates the length of stay for the guest
    {'Name': (input("Please enter the guest's last name for Room 2: ").title()), 
    'Balance ($)': round(random.uniform(0.00,1000.00), 2), 
    'Stay Length (days)': random.randint(1,7)},
    {'Name': (input("Please enter the guest's last name for Room 3: ").title()), 
    'Balance ($)': round(random.uniform(0.00,1000.00), 2), 
    'Stay Length (days)': random.randint(1,7)},
    {'Name': (input("Please enter the guest's last name for Room 4: ").title()), 
    'Balance ($)': round(random.uniform(0.00,1000.00), 2), 
    'Stay Length (days)': random.randint(1,7)},
    {'Name': (input("Please enter the guest's last name for Room 5: ").title()), 
    'Balance ($)': round(random.uniform(0.00,1000.00), 2), 
    'Stay Length (days)': random.randint(1,7)},
    {'Name': (input("Please enter the guest's last name for Room 6: ").title()), 
    'Balance ($)': round(random.uniform(0.00,1000.00), 2), 
    'Stay Length (days)': random.randint(1,7)},
]
 
motel_df = pd.DataFrame(list_guests) #Converts the nested dictionaries into a usable DataFrame for Pandas

def table_sorting(user_input): #Defining the table sorting function
    """
    The table_sorter function sorts the guest list table by the table's keys.
    Keyterms:
    - name
    - balance
    - stay length
    """
    if user_input == "name": #Sorts the table by the 'Name' column alphabetically in descending order
        print(motel_df.sort_values(by=['Name']))
    elif user_input == "balance": #Sorts the table by the 'Balance ($)' column numerically in descending order
        print(motel_df.sort_values(by=['Balance ($)']))
    elif user_input == "stay length": #Sorts the table by the 'Stay Length (days)' column numerically in descending order
        print(motel_df.sort_values(by=['Stay Length (days)']))
    elif user_input == "help":
        help(table_sorting)
        table_sorting(input("Please enter a keyterm: ").lower())
    else: #This is to allow the user to re-type a keyterm, incase of a misspelling
        table_sorting(input("Please enter a keyterm: ").lower()) #Makes the user input lowercased inorder to make the code case insensitive

table_sorting(input("How would you like to sort the data table (type 'help' for more information)?: ").lower()) #Makes the user input lowercased inorder to make the code case insensitive