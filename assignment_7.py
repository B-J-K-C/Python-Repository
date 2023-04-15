#This program randomly generates a list of 100 numbers ranging from 1 to 10, storing the values, and sorting
#the information into their appropriate dictionaries so that they can be later formatted and printed out by
#the program.

import random

random.seed(1)

list_of_numbers=[random.randint(1,10) for i in range(100)] #randomly generates a list of 100 numbers long,
                                                            #ranging from 1 to 10)

dict_one = {"one(s)": 0} #innitializing the ten dictionary keys required to sort the values of the list
dict_two = {"two(s)": 0}
dict_three = {"three(s)": 0}
dict_four = {"four(s)": 0}
dict_five = {"five(s)": 0}
dict_six = {"six(es)": 0}
dict_seven = {"seven(s)": 0}
dict_eight = {"eight(s)": 0}
dict_nine = {"nine(s)": 0}
dict_ten = {"ten(s)": 0}

for n in list_of_numbers: #checks all 100 numbers that were randomly generated in the list
    if list_of_numbers[n] == 1: #the if/elif statements identify which number it is to use the appropriate key
        dict_one["one(s)"] += 1 #adds to total value, by 1, of the given key
    elif list_of_numbers[n] == 2:
        dict_two["two(s)"] += 1
    elif list_of_numbers[n] == 3:
        dict_three["three(s)"] += 1
    elif list_of_numbers[n] == 4:
        dict_four["four(s)"] += 1
    elif list_of_numbers[n] == 5:
        dict_five["five(s)"] += 1
    elif list_of_numbers[n] == 6:
        dict_six["six(es)"] += 1
    elif list_of_numbers[n] == 7:
        dict_seven["seven(s)"] += 1
    elif list_of_numbers[n] == 8:
        dict_eight["eight(s)"] += 1
    elif list_of_numbers[n] == 9:
        dict_nine["nine(s)"] += 1
    else:
        dict_ten["ten(s)"] += 1

dict_numbers = {**dict_one, **dict_two, **dict_three, **dict_four, **dict_five, **dict_six, **dict_seven, 
**dict_eight, **dict_nine, **dict_ten} #concatenates all of the dictionaries (keys and values) into one dictionary

print(dict_numbers)

list_of_numbers = set(list_of_numbers) #removes all duplicates numbers in the list

print(f"Duplicates have been succesfully removed from list_of_numbers, the length of it is now "
f"{len(list_of_numbers)}.")