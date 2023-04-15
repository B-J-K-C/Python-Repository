#This code is meant to create a list of user names based on the first 5 characters of the last names and the first 
#2 characters of the first names of a list of employees (their "Five and Two").
employee_names_list = ['Bob Brody', 'Bob Brody', 'John Brody', 'Tom Brody', 'Bob Charles', 'Frank Charles', 
'Frank Charles', 'Frank Charles', 'John Charles', 'John Charles', 'Tom Charles', 'Bob Dobson', 'Bob Dobson', 
'Frank Dobson', 'Mack Dobson', 'Bob Franklin', 'Frank Franklin', 'John Franklin', 'Rob Franklin', 
'Bob Harrelson', 'Frank Harrelson', 'John Harrelson', 'Rob Harrelson', 'Rob Harrelson', 'Tom Harrelson', 
'Diane Jones', 'Frank Jones', 'John Jones', 'Rob Simpson', 'Tom Simpson'] #list input

def split_function(input_list):
    """
    Takes a list as an input and splits its strings using the spaces as the splitting points,
    it then returns a new list as the output.
    """
    output_list = [] #new output list
    n = 0 #counter for while loop
    while n < len(input_list):
        output_list += [input_list[n].split(' ')] #splits the strings in the input list using the spaces as
            #splitting points, then adding the resulting new strings into the output list
        n += 1 #increases counter
    return output_list #returns new list as output

def user_name_function(input_list):
    """
    Takes a list as an input and combines the first 5 letters of last names and first 2 letters of 
    last names strings to generate usable user names ("Five and Two"). These user names are strings
    that are then returned in an output list.
    """
    output_list = []
    n = 0 #counter for while loop
    while n < len(input_list):
        output_list.append(((input_list[n][1][0:5])+(input_list[n][0][0:2])).lower()) #appends a new string into
            #the output list using the first 5 letters of the last name and the first 2 letters of the first name, 
            #as well as making all the letters in the username lowercase
        n += 1 #increases counter
    return output_list #returns new list of generated usernames

print(user_name_function(split_function(employee_names_list))) #nested function that will print out ba list of 
                                                                #user names based on the employee names list

# Expected Output:
# ['brodybo', 'brodybo', 'brodyjo', 'brodyto', 'charlbo', 'charlfr', 'charlfr', 'charlfr', 'charljo', 
# 'charljo', 'charlto', 'dobsobo', 'dobsobo', 'dobsofr', 'dobsoma', 'frankbo', 'frankfr', 'frankjo', 
# 'frankro', 'harrebo', 'harrefr', 'harrejo', 'harrero', 'harrero', 'harreto', 'jonesdi', 'jonesfr', 
# 'jonesjo', 'simpsro', 'simpsto']