#averages.py is meant to act as a calculator, 
#able to come up with a sum, a count, and a average

sum = 0
count = 0 #our variables
average = 0

while True: #beginning of our while loop, where continue will bring us to
    user_input = input("Please enter a number or enter the letter q to end the program: ") #asks for the user's input
    if user_input == "q": #checks to see if the user wants to end the program
        average = sum / count #comes up with the average at the end of the program
        break #ends the while loop
    else:
        sum += int(user_input) #converts the user's input into an integer after confirming the input
        count += 1 #adds to the count for every iteration of the while loop
        continue #repeats the while loop from the beginning, to ask for another input

print(f"The sum of the numbers entered is {sum}.")
print(f"The count of the numbers entered is {count}.")
print(f"The average of the numbers entered is {average}.")