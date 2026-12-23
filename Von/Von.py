def Banner_Machine(text, symbol):
    print(symbol * (len(text) + 4))
    print(symbol, text, symbol)
    print(symbol * (len(text) + 4))

Banner_Machine("Ada", "*")
Banner_Machine("Hi", "-")
Banner_Machine("Morning", "=")

# Defining a function to generate the next random number using the middle-square method
def Random_Machine(number):
# Calculating the square of the input number
    x = number ** 2
# Cutting the two digits of the squared number
    cut_right = x // 100
# Taking the last four digits of the cut number
    middle = cut_right % 10000
# Returning the middle four digits as the next random number
    return middle
# Testing the Random_Machine function with an initial value 
print(Random_Machine(1234))

# Alphabet for shifting letters
alphabet = "abcdefghijklmnopqrstuvwxyz"
# 1. Shift one letter
def shift_letter(letter, shift):
    if letter in alphabet:
        position = alphabet.index(letter)
        return alphabet[(position + shift) % 26]
    return letter
# 2. Shift a whole text
def shift_text(text, shift):
    result = ""
    for letter in text:
        new_letter = shift_letter(letter, shift)
        result += new_letter
    return result
# 3. Count how many "e"s are in a text
def count_e(text):
    count = 0
    for letter in text:
        if letter == "e":
            count += 1
    return count
# 4. Break the code
message = "bj rjjy mjwj jajwd bjjp"
best = 0
best_shift = 0
best_text = ""

for shift in range(1, 26):
    decoded = shift_text(message, shift)
    count = count_e(decoded)
    if count > best:
        best = count
        best_shift = shift
        best_text = decoded
# Print the decoded message with the best shift
print("Shift:", best_shift)
print("Message:", best_text)