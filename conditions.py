letter1 = "m"
letter2 = "u" #our given variables to test
letter3 = "y"

if letter1 in "aeiou": #compares the first letter with the aeiou string for vowels
    print(f"{letter1} is a vowel")
elif letter1 == "y": #compares the first letter to see if it is y
    print(f"y is a y")
else: #if the first letter is neither a vowel or y, it is a consonant
    print(f"{letter1} is a consonant")

if letter2 in "aeiou": #compares the second letter with the aeiou string for vowels
    print(f"{letter2} is a vowel")
elif letter2 == "y": #compares the second letter to see if it is y
    print(f"y is a y")
else: #if the second letter is neither a vowel or y, it has to be a consonant
    print(f"{letter2} is a consonant")

if letter3 in "aeiou": #compares the third letter with the aeiou string for vowels
    print(f"{letter3} is a vowel")
elif letter3 == "y": #compares the third letter to see if it is y
    print(f"y is a y")
else: #if the third letter is neither a vowel or y, it has to be a consonant
    print(f"{letter3} is a consonant")