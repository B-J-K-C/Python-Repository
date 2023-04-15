#Creates a list from 1 to 50, skipping and printing every other number

number_list = list(range(1,51)) #initializes a list including numbers from 1 to 50

for n in number_list:
    if (n % 2 == 0): #identifies even numbers by divinding numbers by two and seeing which ones don't have remainders
        number_list.remove(n) #skips every other number by removing even numbers from the number_list

print(number_list)