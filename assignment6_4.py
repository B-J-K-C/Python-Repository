#Takes the phrase: "The only thing we have to fear is fear itself" and adds the letters "way" to the end of every
#word that begins with a vowel (excluding y), and puts the first letter of every word that doesn't start with a
#vowel (including y) and puts it at the end of the word, as well as add the letters "ay" to the end of that.

phrase = "The only thing we have to fear is fear itself"
phrase_list = phrase.split(" ") #seperates the words in the original string into different listed strings by 
                                #using the spaces
new_list = [] #initializes the list we are going to use to store the modified phrase
counter = 0

while counter < len(phrase_list):
    word = phrase_list[counter] #converts list item into a useable string for the if statement to compare with
    if word[0] in "aeiou": #checks the first letter of each word to see if it begins with a vowel
        new_list.append((word) + "way") #append allows us to add this item to the (already initialized) new_list
        counter += 1
        continue
    else: #the word must not begin with a vowel
        new_list.append((word[1:len(word)]) + (word[0]) + "ay") #append allows us to add this item to the (already 
        counter += 1                                            #initialized) new_list
        continue

new_phrase = " ".join(new_list) #takes all the words from the new_list and combines them into a single string
print(new_phrase)