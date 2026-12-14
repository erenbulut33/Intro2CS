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