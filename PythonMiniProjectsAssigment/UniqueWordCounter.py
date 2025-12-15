text = input("Enter a paragraph: ")

punctuation = ".,!?;:"
clean_text = ""

for ch in text:
    if ch not in punctuation:
        clean_text += ch

clean_text = clean_text.lower()

words = clean_text.split()

unique_words = set(words)
print("Total unique words:", len(unique_words))

freq = {}
for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)

print("\nTop 5 most frequent words:")
for word, count in sorted_words[:5]:
    print(word, ":", count)
