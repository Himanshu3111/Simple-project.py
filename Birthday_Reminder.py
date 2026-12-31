birthdays = {}

print("Welcome to the Birthday Reminder!")

while True:
    print()
    print("1. Add a birthday")
    print("2. See all birthdays")
    print("3. Who has a birthday this month?")
    print("4. Quit")

    choice = input("Choose a number: ")

    if choice == "1":
        name = input("Name: ")
        day = int(input("Birthday day (1 to 31): "))
        month = int(input("Birthday month (1 to 12): "))
        birthdays[name] = (day, month)
        print("Birthday saved!")

    elif choice == "2":
        if len(birthdays) == 0:
            print("No birthdays yet.")
        else:
            for name in birthdays:
                day, month = birthdays[name]
                print(name, ":", day, "/", month)

    elif choice == "3":
        this_month = int(input("Which month is it now? (1 to 12): "))
        found = False

        for name in birthdays:
            day, month = birthdays[name]
            if month == this_month:
                print(name, "has a birthday on day", day)
                found = True

        if found == False:
            print("No birthdays this month.")

    elif choice == "4":
        print("Bye!")
        break

    else:
        print("Please choose 1, 2, 3, or 4.")
