print("Welcome to the Bill Splitter!")

bill = float(input("Total bill (in Rs): "))
tip_percent = float(input("Tip percent (type 0 for no tip): "))
people = int(input("How many people? "))

tip = bill * tip_percent / 100
total = bill + tip
each = total / people

print()
print("Bill:", bill)
print("Tip:", round(tip, 2))
print("Total to pay:", round(total, 2))
print("Each person pays: Rs", round(each, 2))
