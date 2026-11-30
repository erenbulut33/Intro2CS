# The words that I know
words = 100
# First day
days = 0
# How many words I want to learn
while words < 1000:
# The percentage of the words that I will forget each day
    words -= words * 0.02
# The number of words that I will learn each day
    words += 30
# How many days it will take to learn 1000 words
    days += 1
# Printing the number of days it will take to learn 1000 words and the number of words I will know at that time
print(days, round(words, 1))