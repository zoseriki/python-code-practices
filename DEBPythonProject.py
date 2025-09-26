# 1.) Ask the user to enter their first name and then display the length of their name.
first_name = input("Enter your first name: ")
print("Your name has " + str(len(first_name)) + " characters.")

# 2.) Ask the user for first name and surname, join with a space, and display the name and length.
first_name = input("Enter your first name: ")
surname = input("Enter your surname: ")
print("Your full name is " + first_name + " " + surname)
print("Your name has " + str(len(first_name) + len(surname)) + " characters.")

#3.) Ask the user for names in lower case, convert to title case, join, and display.
first_name = input("Enter your first name in lowercase: ")
surname = input("Enter your surname in lowercase: ")
print("Your full name is: " + first_name.title() + " " + surname.title())

# 4. Ask the user for a nursery rhyme, display length, and substring.
rhyme = input("Type the first line of a nursery rhyme: ")
print("The length of the string is: " + str(len(rhyme)) + " characters.")
start = int(input("Enter a starting number: "))
end = int(input("Enter an ending number: "))
print("Substring: " + rhyme[start:end])

# 5. Ask the user for a word and display in uppercase.
word = input("Enter any word: ")
print("Uppercase: " + word.upper() + "\n")

# 6. Ask the user for first name. If < 5 chars, ask for surname, join, and display in uppercase. Else display lowercase.
first_name = input("Enter your first name: ")
if len(first_name) < 5:
    surname = input("Enter your surname: ")
    name = (first_name + surname).upper()
    print("Combined name in uppercase: " + name)
else:
    print("Your first name in lowercase: " + first_name.lower())
print()

# 7. Pig Latin converter
word = input("Enter a word to convert into Pig Latin: ").lower()
vowels = "aeiou"

if word[0] in vowels:
    pig_latin = word + "way"
else:
    pig_latin = word[1:] + word[0] + "ay"

print("Pig Latin: " + pig_latin)