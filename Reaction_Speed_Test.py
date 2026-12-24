import random
import time

print("Welcome to the Reaction Speed Test!")
print("When you see GO!, press Enter as fast as you can.")

best = None

while True:
    print()
    answer = input("Press Enter to start (or type quit): ").lower()

    if answer == "quit":
        break

    print("Get ready...")
    time.sleep(random.randint(2, 5))

    print("GO!")
    start = time.time()
    input()
    end = time.time()

    speed = round(end - start, 2)
    print("Your time:", speed, "seconds")

    if best is None or speed < best:
        best = speed
        print("New best time!")

    if speed < 0.3:
        print("Wow! Super fast!")
    elif speed < 0.6:
        print("Good speed!")
    else:
        print("You can be faster. Try again!")

    print("Your best time:", best, "seconds")

print()
print("Thanks for playing! Your best time was:", best)
