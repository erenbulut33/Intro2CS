def frame(text, symbol):
    print(symbol * (len(text) + 4))
    print(symbol, text, symbol)
    print(symbol * (len(text) + 4))

frame("Ada", "*")
frame("Hi", "-")
frame("Morning", "=")