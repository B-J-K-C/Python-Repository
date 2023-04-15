#Using the following number list, this program creates a new list that replaces the numbers with the words 
#"positive", "negative", and "zero", respective to the number in the first list that they represent

number_list = [-2, 1, -2, 7, -8, -5, 0, 5, 10, -6, 7]
new_list = []
counter = 0

while counter < len(number_list):
    if number_list[counter] < 0: #anything less than zero is negative
        new_list.append("negative")
        counter += 1
        continue
    elif number_list[counter] > 0: #anything greater than zero is positve
        new_list.append("positive")
        counter += 1
        continue
    else: #has to be zero if not greater or less than
        new_list.append("zero")
        counter += 1
        continue

print(new_list)