import random
import time

sentences = [
    "The sun rises in the east",
    "Python is easy to learn",
    "I love to eat hot samosa",
    "Practice makes a man perfect",
    "Cricket is loved by all Indians",
]

best = None

print("Welcome to the Typing Speed Test!")
print("Type the sentence exactly as you see it.")

while True:
    print()
    answer = input("Press Enter to start (or type quit): ").lower()

    if answer == "quit":
        break

    sentence = random.choice(sentences)
    print()
    print("Type this:")
    print(sentence)
    print()

    start = time.time()
    typed = input()
    end = time.time()

    seconds = round(end - start, 2)
    words = len(sentence.split())
    speed = round(words / seconds * 60)

    if typed == sentence:
        print("Perfect! No mistakes.")
    else:
        print("You made some mistakes.")

    print("Your time:", seconds, "seconds")
    print("Your speed:", speed, "words per minute")

    if typed == sentence and (best is None or seconds < best):
        best = seconds
        print("New best time!")

if best is not None:
    print()
    print("Your best time was:", best, "seconds")

print("Thanks for playing!")
