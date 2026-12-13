print("Welcome to the Marks Manager!")
print()

marks = {}

count = int(input("How many subjects? "))

for i in range(count):
    subject = input("Subject name: ")
    number = float(input("Marks out of 100: "))
    marks[subject] = number

total = 0
for subject in marks:
    total = total + marks[subject]

percentage = total / count

best = max(marks, key=marks.get)
weakest = min(marks, key=marks.get)

print()
print("------ RESULT ------")

for subject in marks:
    print(subject, ":", marks[subject])

print("--------------------")
print("Total:", total, "out of", count * 100)
print("Percentage:", round(percentage, 2), "%")
print("Best subject:", best)
print("Weakest subject:", weakest)

if percentage >= 75:
    print("Grade: A. Excellent!")
elif percentage >= 60:
    print("Grade: B. Good job!")
elif percentage >= 40:
    print("Grade: C. You can do better.")
else:
    print("Grade: D. Work harder!")
