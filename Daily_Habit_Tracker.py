print("Welcome to the Habit Tracker!")
print()

habits = []

count = int(input("How many habits do you want to track? "))

for i in range(count):
    habit = input("Habit name: ")
    habits.append(habit)

print()
print("Did you do these habits today? Type yes or no.")
print()

done = []
missed = []

for habit in habits:
    answer = input(habit + "? ").lower()

    if answer == "yes":
        done.append(habit)
    else:
        missed.append(habit)

percent = len(done) / count * 100

print()
print("------ TODAY'S REPORT ------")
print("Done:", len(done), "out of", count)
print("Score:", round(percent), "%")

if len(done) > 0:
    print()
    print("Well done! You completed:")
    for habit in done:
        print("-", habit)

if len(missed) > 0:
    print()
    print("Try again tomorrow:")
    for habit in missed:
        print("-", habit)

print()
if percent == 100:
    print("Perfect day! Keep going!")
elif percent >= 50:
    print("Good work! Do a little more tomorrow.")
else:
    print("Do not give up. Start small!")