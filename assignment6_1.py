#Sorts the list into ascending order and prints out both the smallest value and the largest value in the list

number_list = [15, 70, 15, 38, 49, 98, 62, 89, 2, 21, 40, 74, 36, 36, 65, 1, 55, 16, 24, 56] #the given list
number_list.sort() #sorts the given list into ascending order (smallest to largest) 

print(f"The smallest value is {number_list[0]}") #displays the first number listed because it should be the 
                                                #smallest number after the list was sorted into ascending order
print(f"The largest value is {number_list[-1]}") #displays the last number listed because it should be the 
                                                #largest number after the list was sorted into ascending order