# Defining a list of words to pluralize
words = ["bus", "box", "city", "day", "cat", "buzz", "child", "mouse"]
# Defining a dictionary of irregular plural forms
irregular_plural = {"child": "children", "mouse": "mice"}
# Creating an empty list to store the plural forms of the words
plurals = []
# Loop through each word in the list and apply the pluralization rules
for word in words:
    # Rule 1: Check if the word is in the irregular plural dictionary
    if word in irregular_plural:
        plural = irregular_plural[word]
    # Rule 2: Check if the word ends with "s", "x", or "z" and add "es"    
    elif word[-1] in "sxz":
        plural = word + "es"
    # Rule 3: If the word ends in a consonant + "y" change "y" to "ies" 
    elif word[-1] == "y" and word[-2] not in "aeiou":
        plural = word[:-1] + "ies"    
    # Rule 4: For all other cases, add "s" to the end of the word
    else:
        plural = word + "s"
    plurals.append(plural)
# Count the vowels in the current plural, letter by letter
    vowel = 0
    for letter in plural:
        if letter in "aeiou":
            vowel += 1
    print(word, plural, vowel)
total = 0
index = 0   
# Add the lengths of the plural words until the total is greater than or equal to 30
while total < 30:
    total += len(plurals[index])
    index += 1
print(index)