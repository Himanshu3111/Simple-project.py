import time
import random

sentences = [
    "Python is a powerful programming language.",
    "Artificial intelligence is changing the world.",
    "Practice makes a person perfect.",
    "Machine learning helps computers learn from data.",
    "Coding improves logical thinking and problem solving."
]

print("===== TYPING SPEED TESTER =====")
print("\nType the following sentence as fast as possible:\n")

sentence = random.choice(sentences)

print(sentence)

input("\nPress ENTER when you are ready...")

start = time.time()

typed_text = input("\nStart typing: ")

end = time.time()

time_taken = end - start

words = len(typed_text.split())

wpm = (words / time_taken) * 60

correct = sum(
    1 for a, b in zip(sentence, typed_text) if a == b
)

accuracy = (correct / len(sentence)) * 100

print("\n===== YOUR RESULTS =====")
print(f"Time Taken: {time_taken:.2f} seconds")
print(f"Typing Speed: {wpm:.2f} WPM")
print(f"Accuracy: {accuracy:.2f}%")

if wpm >= 50:
    print("Excellent typing speed!")
elif wpm >= 30:
    print("Good job!")
else:
    print("Keep practicing!")