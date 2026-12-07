print("Welcome to the Shopping Bill!")
print("Type 'done' when you finish.")
print()

items = []
total = 0

while True:
    name = input("Item name: ")

    if name == "done":
        break

    price = float(input("Price in Rs: "))
    quantity = int(input("How many? "))

    cost = price * quantity
    items.append((name, quantity, cost))
    total = total + cost

print()
print("------ YOUR BILL ------")

for name, quantity, cost in items:
    print(name, "x", quantity, "= Rs", cost)

print("-----------------------")
print("Total: Rs", total)
print("Thank you! Visit again!")
