print("Welcome to the Word Counter!")

sentence = input("Type a sentence: ")

words = sentence.split()

longest = ""
for word in words:
    if len(word) > len(longest):
        longest = word

print()
print("Number of words:", len(words))
print("Number of letters (with spaces):", len(sentence))
print("Longest word:", longest)
print("In capital letters:", sentence.upper())
