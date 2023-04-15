import pathlib, shutil #imports pathlib and shutil modules

current_path = pathlib.Path.cwd() #creates a path object that represents your current working directory

print(current_path) #prints out your current directory's path

directory = pathlib.Path.cwd() / "folder_week11" #creates a new path object that will be used to create a new 
                                                #folder called "folder_week11"

directory.mkdir(parents = False, exist_ok = False) #creates a new directory using the path created

week11_path = pathlib.Path.cwd() / "folder_week11" / "week11.txt" #uses the path that created to make the 
                    #"folder_week11" directory to create a path used to create the text file "week11.txt"

week11_path.touch() #creates the "week11.txt" file as a blank file

week11_string = "Test: Writing to file." #creates a string variable that will be used to write text to the
with week11_path.open("a") as f:        #"week_11.txt" text file
    f.write(week11_string)

read_week11 = open(pathlib.Path.cwd() / "folder_week11" / "week11.txt")
print(read_week11.readline()) #prints out the the file contents to confirm that text was written.

directory = pathlib.Path.cwd() / "folder_week11" / "folder2_week11" #creates a new path object that will be used 
                                                                    #to create a new folder called "folder2_week11"

directory.mkdir(parents = False, exist_ok = False) #creates a new directory using the path created

week11_path = pathlib.Path.cwd() / "folder_week11" / "folder2_week11" / "week11_2.txt" #uses the path that was 
#for the "folder2_week11" directory and creates a path that will be used to create the text file "week11_2.txt"

week11_path.touch() #uses the method to create the "week11_2.txt" file as a blank file.

directory = pathlib.Path.cwd() / "folder_week11" #navigates back to the folder_week11 directory

for file in directory.rglob( '*.txt' ): #uses rglob() method to print out the txt files that have been created in 
    print(file)                         #this directory and the subdirectories