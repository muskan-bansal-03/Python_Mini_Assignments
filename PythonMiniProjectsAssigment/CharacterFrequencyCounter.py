text = input("Enter string: ")

freq = {ch: text.count(ch) for ch in text}
print(freq)
