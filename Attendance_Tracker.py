print("Welcome to the Attendance Tracker!")
print()

attendance = {}

count = int(input("How many subjects? "))

for i in range(count):
    subject = input("Subject name: ")
    total = int(input("Total classes: "))
    attended = int(input("Classes you attended: "))
    attendance[subject] = (attended, total)

print()
print("------ ATTENDANCE REPORT ------")

low_subjects = []

for subject in attendance:
    attended, total = attendance[subject]
    percent = attended / total * 100

    if percent >= 75:
        status = "Safe"
    else:
        status = "LOW"
        low_subjects.append(subject)

    print(subject, ":", attended, "/", total, "=", round(percent, 1), "% ->", status)

print("-------------------------------")

if len(low_subjects) == 0:
    print("Great! Your attendance is safe in all subjects.")
else:
    print("Low attendance in:")
    for subject in low_subjects:
        print("-", subject)
    print("Please attend more classes!")